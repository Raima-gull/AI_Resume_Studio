from fastapi import APIRouter, Depends, HTTPException
from datetime import datetime, timezone
from bson import ObjectId
from ..deps import current_user
from ..database import cover_letters, resumes
from ..schemas.common import CoverLetterIn
from ..services.ollama_service import generate, AIUnavailable

router = APIRouter(prefix="/api/cover-letters", tags=["Cover Letters"])


COVER_LETTER_PROMPT = """
You are an expert career coach and professional cover letter writer.

Write a compelling, personalized, and professional cover letter using ONLY the
information provided below. The tone should be confident, warm, and tailored
to the specific role and company.

STRICT RULES:
1. Do NOT invent any company, degree, skill, or achievement that is not provided.
2. Use the candidate's ACTUAL experience and skills — no fabrications.
3. If the job description is provided, tailor the letter to match its keywords
   and requirements.
4. Address the hiring manager professionally. If no name is given, use
   "Hiring Manager" or "Dear Hiring Team".
5. Length: 3 to 4 paragraphs, around 250-350 words.
6. Structure:
   - Opening: Mention the role and company with enthusiasm.
   - Body 1: Highlight the most relevant experience and a key achievement.
   - Body 2: Connect the candidate's skills to the job requirements.
   - Closing: Express eagerness for an interview and thank the reader.
7. Return ONLY the letter text — no headings, no markdown, no explanations.
8. Do NOT use placeholders like [Your Name] or [Company] — fill everything
   with the actual details provided below.
9. Do NOT include a subject line or "Dear Sir/Madam" if a name isn't available.

CANDIDATE INFORMATION:
Name: __NAME__
Target Job Title: __JOB_TITLE__
Target Company: __COMPANY__

Job Description:
__JOB_DESCRIPTION__

Candidate's Relevant Experience:
__EXPERIENCE__

Candidate's Resume (if provided):
__RESUME__

Write the complete cover letter now.
"""


@router.post("/generate")
async def create(payload: CoverLetterIn, user=Depends(current_user)):
    # Load resume context if provided
    resume_context = ""
    candidate_name = ""

    if payload.resume_id:
        if not ObjectId.is_valid(payload.resume_id):
            raise HTTPException(404, "Resume not found")
        r = resumes.find_one({
            "_id": ObjectId(payload.resume_id),
            "user_id": str(user["_id"])
        })
        if not r:
            raise HTTPException(404, "Resume not found")
        resume_data = r.get("data", {})
        candidate_name = resume_data.get("personal", {}).get("full_name", "")
        resume_context = str(resume_data)

    # Fallback name from logged-in user
    if not candidate_name:
        candidate_name = user.get("name", "the candidate")

    # Fill the template
    prompt = (
        COVER_LETTER_PROMPT
        .replace("__NAME__", candidate_name or "the candidate")
        .replace("__JOB_TITLE__", payload.job_title or "the position")
        .replace("__COMPANY__", payload.company_name or "the company")
        .replace("__JOB_DESCRIPTION__", payload.job_description or "(Not provided)")
        .replace("__EXPERIENCE__", payload.experience or "(Not provided)")
        .replace("__RESUME__", resume_context or "(Not provided)")
    )

    try:
        content = await generate(prompt)
    except AIUnavailable as e:
        raise HTTPException(503, str(e))

    doc = {
        "user_id": str(user["_id"]),
        "job_title": payload.job_title,
        "company_name": payload.company_name,
        "content": content,
        "created_at": datetime.now(timezone.utc),
    }
    rid = cover_letters.insert_one(doc).inserted_id

    return {"id": str(rid), "content": content}


@router.get("")
def list_letters(user=Depends(current_user)):
    return [
        {
            "id": str(x["_id"]),
            "job_title": x["job_title"],
            "company_name": x["company_name"],
            "content": x["content"],
            "created_at": x.get("created_at"),
        }
        for x in cover_letters.find({"user_id": str(user["_id"])}).sort("created_at", -1)
    ]


@router.delete("/{lid}")
def delete_letter(lid: str, user=Depends(current_user)):
    if not ObjectId.is_valid(lid):
        raise HTTPException(404, "Letter not found")
    result = cover_letters.delete_one({
        "_id": ObjectId(lid),
        "user_id": str(user["_id"])
    })
    if not result.deleted_count:
        raise HTTPException(404, "Letter not found")
    return {"message": "Letter deleted"}