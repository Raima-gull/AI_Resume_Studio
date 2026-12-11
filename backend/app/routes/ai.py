import io
import json
import re
import zipfile
import xml.etree.ElementTree as ET

import fitz

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    UploadFile,
    File,
    Form
)

from ..deps import current_user
from ..schemas.common import GenerateIn
from ..services.ollama_service import generate, AIUnavailable


router = APIRouter(prefix="/api/ai", tags=["AI"])


RESUME_SCHEMA = {
    "personal": {
        "full_name": "",
        "professional_title": "",
        "email": "",
        "phone": "",
        "address": "",
        "linkedin": "",
        "github": "",
        "portfolio": ""
    },
    "summary": "",
    "experience": [],
    "education": [],
    "skills": [],
    "projects": [],
    "certifications": [],
    "languages": [],
    "achievements": [],
    "volunteer": [],
    "publications": [],
    "interests": []
}


PROMPTS = {
    "summary": """
You are a professional resume writer.
Write a professional resume summary using only the candidate's supplied information.
Do not invent qualifications, experience, skills or achievements.
Return only the professional summary.
""",

    "experience": """
You are a professional resume writer.
Rewrite the candidate's actual work experience into clear and professional resume bullet points.
Do not invent companies, dates, responsibilities or achievements.
Return only the rewritten experience.
""",

    "skills": """
Organize the candidate's actual skills into professional categories.
Do not add skills that the candidate has not provided.
Return only the categorized skills.
""",

    "cover_letter": """
Write a professional cover letter using only the candidate's provided details and target job information.
Do not invent experience, qualifications or achievements.
Return only the cover letter.
""",

    "full_resume": """
You are an expert professional ATS resume writer.

Your ONLY task is to extract the information from the CANDIDATE INFORMATION below and convert it into a strict JSON format.

STRICT RULES:
1. Do NOT invent any data. Use ONLY the provided information.
2. If a section is missing in the input, return an empty array [] or empty string "" for it.
3. Copy the personal details exactly as provided.
4. You MUST return a valid JSON object. Do not include any text before or after the JSON.

JSON SCHEMA:
{
  "personal": {
    "full_name": "",
    "professional_title": "",
    "email": "",
    "phone": "",
    "address": "",
    "linkedin": "",
    "github": "",
    "portfolio": ""
  },
  "summary": "",
  "experience": [
    {
      "job_title": "",
      "company": "",
      "start_date": "",
      "end_date": "",
      "description": "",
      "responsibilities": [],
      "achievements": []
    }
  ],
  "education": [
    {
      "degree": "",
      "institute": "",
      "start_date": "",
      "end_date": "",
      "description": ""
    }
  ],
  "skills": [],
  "projects": [
    {
      "name": "",
      "description": "",
      "technologies": []
    }
  ],
  "certifications": [],
  "languages": [],
  "achievements": [],
  "volunteer": [],
  "publications": [],
  "interests": []
}

CANDIDATE INFORMATION:
__CONTENT__

ADDITIONAL CONTEXT:
__CONTEXT__

Generate ONLY the JSON object now.
""",
}


def has_content(value):
    if value is None: return False
    if isinstance(value, str): return bool(value.strip())
    if isinstance(value, list): return any(has_content(item) for item in value)
    if isinstance(value, dict): return any(has_content(item) for item in value.values())
    return bool(value)


def clean_string(value):
    if isinstance(value, str): return value.strip()
    return ""


def is_supported_personal_value(value, source_text, field):
    if not isinstance(value, str) or not value.strip(): return False
    source = (source_text or "").lower()
    candidate = value.strip().lower()
    if not candidate: return False
    if candidate in source: return True
    if field == "phone":
        source_digits = re.sub(r"\D", "", source)
        candidate_digits = re.sub(r"\D", "", candidate)
        return bool(candidate_digits) and candidate_digits in source_digits
    return False


def clean_resume_list(value):
    if not isinstance(value, list): return []
    return [item for item in value if has_content(item)]


def extract_pdf(content: bytes) -> str:
    try:
        document = fitz.open(stream=content, filetype="pdf")
        pages = [page.get_text("text") for page in document]
        document.close()
        return "\n".join(pages).strip()
    except Exception as error:
        raise HTTPException(status_code=400, detail=f"Unable to read PDF: {error}")


def extract_docx(content: bytes) -> str:
    try:
        with zipfile.ZipFile(io.BytesIO(content)) as archive:
            xml_content = archive.read("word/document.xml")
        root = ET.fromstring(xml_content)
        namespaces = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        paragraphs = []
        for paragraph in root.findall(".//w:p", namespaces):
            words = [node.text for node in paragraph.findall(".//w:t", namespaces) if node.text]
            if words: paragraphs.append("".join(words))
        return "\n".join(paragraphs).strip()
    except Exception as error:
        raise HTTPException(status_code=400, detail=f"Unable to read DOCX: {error}")


def extract_file(filename: str, content: bytes) -> str:
    extension = filename.lower().rsplit(".", 1)[-1]
    if extension == "pdf": return extract_pdf(content)
    if extension == "docx": return extract_docx(content)
    if extension == "txt":
        try: return content.decode("utf-8").strip()
        except UnicodeDecodeError: raise HTTPException(status_code=400, detail="Invalid text file encoding.")
    raise HTTPException(status_code=400, detail="Only PDF, DOCX and TXT files are supported.")


def parse_resume_json(result: str, source_text: str = "") -> dict:
    cleaned = result.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)

    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError:
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start == -1 or end == -1:
            raise HTTPException(status_code=502, detail="AI did not return valid CV JSON. Please try again.")
        try:
            data = json.loads(cleaned[start:end + 1])
        except json.JSONDecodeError:
            raise HTTPException(status_code=502, detail="AI returned invalid CV JSON. Please try again.")

    if not isinstance(data, dict):
        raise HTTPException(status_code=502, detail="AI returned an invalid CV structure.")

    resume = {
        "personal": RESUME_SCHEMA["personal"].copy(),
        "summary": "", "experience": [], "education": [], "skills": [],
        "projects": [], "certifications": [], "languages": [],
        "achievements": [], "volunteer": [], "publications": [], "interests": []
    }

    personal = data.get("personal", {})
    if isinstance(personal, dict):
        for key in resume["personal"]:
            value = clean_string(personal.get(key, ""))
            if is_supported_personal_value(value, source_text, key):
                resume["personal"][key] = value
            else:
                resume["personal"][key] = ""

    summary = data.get("summary", "")
    if isinstance(summary, str): resume["summary"] = summary.strip()

    list_fields = ["experience", "education", "skills", "projects", "certifications", "languages", "achievements", "volunteer", "publications", "interests"]
    for field in list_fields:
        resume[field] = clean_resume_list(data.get(field, []))

    tech_kws = ['html', 'css', 'js', 'javascript', 'react', 'node', 'flutter', 'dart', 'php', '.net', 'sql', 'mongo', 'firebase', 'api', 'python', 'java', 'c++', 'git', 'office', 'word', 'excel', 'computer']
    temp_skills = []
    temp_strengths = resume.get("achievements", [])

    for skill in resume.get("skills", []):
        txt = str(skill).lower()
        if any(k in txt for k in tech_kws): temp_skills.append(skill)
        else: temp_strengths.append(skill)

    resume["skills"] = temp_skills
    resume["achievements"] = temp_strengths
    return resume


async def run_ai(prompt: str, action: str = "", source_text: str = ""):
    # 🚨 Yahan json_mode=True pass kiya hai agar action full_resume hai
    is_json = (action == "full_resume")
    
    try:
        result = await generate(prompt, json_mode=is_json)
        if not result or not result.strip():
            raise HTTPException(status_code=503, detail="AI returned an empty response.")

        if action == "full_resume":
            resume = parse_resume_json(result, source_text)
            return {"resume": resume}

        return {"content": result.strip()}

    except AIUnavailable as error:
        raise HTTPException(status_code=503, detail=str(error))


@router.post("/generate")
async def ai_generate(payload: GenerateIn, user=Depends(current_user)):
    if payload.action not in PROMPTS:
        raise HTTPException(status_code=400, detail="Unsupported AI action.")
    if not payload.content or not payload.content.strip():
        raise HTTPException(status_code=400, detail="Please enter your information.")

    prompt = PROMPTS[payload.action].replace("__CONTENT__", payload.content).replace("__CONTEXT__", str(payload.context))
    return await run_ai(prompt, payload.action, payload.content)


@router.post("/generate-from-cv")
async def generate_from_cv(file: UploadFile = File(...), action: str = Form("full_resume"), context: str = Form(""), user=Depends(current_user)):
    if action not in PROMPTS:
        raise HTTPException(status_code=400, detail="Unsupported AI action.")
    if not file.filename:
        raise HTTPException(status_code=400, detail="Please select a CV file.")

    content = await file.read()
    if not content: raise HTTPException(status_code=400, detail="Uploaded file is empty.")
    if len(content) > 10 * 1024 * 1024: raise HTTPException(status_code=400, detail="File size must be under 10 MB.")

    cv_text = extract_file(file.filename, content)
    if len(cv_text.strip()) < 30: raise HTTPException(status_code=400, detail="Could not extract enough text from this CV. Please upload a text-based PDF or DOCX.")

    prompt = PROMPTS[action].replace("__CONTENT__", cv_text).replace("__CONTEXT__", context)
    return await run_ai(prompt, action, cv_text + "\n" + context)