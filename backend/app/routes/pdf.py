# from fastapi import APIRouter, HTTPException
# from fastapi.responses import Response
# from bson import ObjectId
# from io import BytesIO
# from xml.sax.saxutils import escape
# from weasyprint import HTML

# from ..database import db  # ✅ Aapki database.py se db import ho raha hai

# router = APIRouter(prefix="/api/pdf", tags=["PDF"])

# # ==========================================
# # HELPER FUNCTIONS
# # ==========================================
# def _esc(v):
#     return escape(str(v or ""))

# def _as_text(v):
#     if isinstance(v, str): return v
#     if isinstance(v, dict): return v.get("name") or v.get("title") or v.get("description") or ""
#     return str(v) if v else ""

# def _normalize_list(v):
#     if isinstance(v, list): return [item for item in v if item]
#     if isinstance(v, str) and v.strip(): return [v.strip()]
#     return []

# def _initials(name: str) -> str:
#     parts = [p for p in str(name or "").split() if p]
#     return "".join([p[0] for p in parts[:2]]).upper() or "CV"

# def build_resume(data: dict, template: str = "modern", accent: str = "#6e1736") -> bytes:
#     personal = data.get("personal", {}) or {}
#     name = _esc(personal.get("full_name") or "Your Name")
#     role = _esc(personal.get("professional_title") or "")
    
#     contacts = [personal.get(k) for k in ["email", "phone", "address", "linkedin", "github", "portfolio"] if personal.get(k)]
#     contact_html = "".join(f"<div>{_esc(c)}</div>" for c in contacts)

#     exp_html = ""
#     for x in _normalize_list(data.get("experience")):
#         if not isinstance(x, dict): continue
#         bullets = ""
#         resp = x.get("responsibilities", "")
#         if isinstance(resp, str): resp = resp.split("\n")
#         for b in (resp or []):
#             if b and str(b).strip():
#                 bullets += f"<li>{_esc(b)}</li>"
#         exp_html += f"""
#         <div class="entry">
#           <div class="entry-head">
#             <strong>{_esc(x.get('job_title',''))}</strong>
#             <span class="date">{_esc(x.get('start_date',''))} – {_esc(x.get('end_date',''))}</span>
#           </div>
#           <div class="entry-sub">{_esc(x.get('company',''))}</div>
#           {f'<p>{_esc(x.get("description",""))}</p>' if x.get('description') else ''}
#           {f'<ul class="bullets">{bullets}</ul>' if bullets else ''}
#         </div>"""

#     edu_html = ""
#     for e in _normalize_list(data.get("education")):
#         if isinstance(e, dict):
#             edu_html += f"""
#             <div class="edu-item">
#               <div class="edu-degree">{_esc(e.get('degree',''))}</div>
#               <div class="edu-inst">{_esc(e.get('institute',''))}</div>
#               <div class="edu-date">{_esc(e.get('start_date',''))} {('- ' + _esc(e.get('end_date',''))) if e.get('end_date') else ''}</div>
#             </div>"""

#     skills_html = ""
#     for s in _normalize_list(data.get("skills")):
#         txt = _as_text(s)
#         if txt:
#             skills_html += f"<li>{_esc(txt)}</li>"

#     summary = _esc(data.get("summary", ""))

#     html_content = f"""
#     <!DOCTYPE html>
#     <html>
#     <head>
#     <meta charset="utf-8">
#     <style>
#       @page {{ size: A4; margin: 0; }}
#       * {{ box-sizing: border-box; }}
#       body {{ font-family: 'Helvetica', Arial, sans-serif; margin: 0; color: #333; font-size: 11px; background: #fff; }}

#       .header {{
#         background-color: {accent}; color: white;
#         padding: 28px 32px;
#         display: flex; justify-content: space-between; align-items: center;
#         border-bottom: 5px solid #d4a017;
#       }}
#       .header-left {{ display: flex; align-items: center; gap: 16px; }}
#       .avatar {{
#         width: 64px; height: 64px; border-radius: 50%;
#         background: rgba(255,255,255,0.2);
#         display: flex; align-items: center; justify-content: center;
#         font-size: 22px; font-weight: bold;
#         border: 2px solid rgba(255,255,255,0.4);
#       }}
#       .header h1 {{ margin: 0; font-size: 26px; font-weight: bold; }}
#       .header .role {{ color: #d4a017; font-size: 12px; text-transform: uppercase; font-weight: bold; margin-top: 4px; letter-spacing: 0.5px; }}
#       .contact {{ font-size: 10px; text-align: right; line-height: 1.6; color: rgba(255,255,255,0.9); }}

#       .body-grid {{ display: flex; }}
#       .sidebar {{ width: 32%; background: #f8fafc; padding: 24px; border-right: 1px solid #e2e8f0; }}
#       .main {{ width: 68%; padding: 24px; }}

#       h2 {{
#         color: {accent}; font-size: 11px; text-transform: uppercase;
#         letter-spacing: 1px; margin: 0 0 10px;
#         border-bottom: 2px solid #d4a017; padding-bottom: 3px;
#         display: inline-block;
#       }}
#       .section {{ margin-bottom: 20px; }}

#       .entry {{ margin-bottom: 14px; }}
#       .entry-head {{ display: flex; justify-content: space-between; align-items: baseline; }}
#       .entry-head strong {{ font-size: 12px; color: #111; }}
#       .date {{ font-size: 9px; color: #666; font-weight: bold; }}
#       .entry-sub {{ color: {accent}; font-size: 11px; font-weight: bold; margin: 2px 0 4px; }}
#       .entry p {{ font-size: 10.5px; color: #555; margin: 3px 0; line-height: 1.5; }}
#       .bullets {{ margin: 4px 0 0; padding-left: 16px; list-style-type: disc; }}
#       .bullets li {{ font-size: 10.5px; color: #333; margin-bottom: 2px; line-height: 1.4; }}

#       .summary {{ font-size: 11px; line-height: 1.6; color: #444; text-align: justify; }}

#       .edu-item {{ margin-bottom: 10px; }}
#       .edu-degree {{ font-weight: bold; font-size: 11.5px; color: #111; }}
#       .edu-inst {{ font-size: 10.5px; color: #555; }}
#       .edu-date {{ font-size: 9px; color: #888; }}

#       .sidebar ul {{ list-style: none; padding: 0; margin: 0; }}
#       .sidebar li {{
#         font-size: 10.5px; color: #333; margin-bottom: 5px;
#         padding-left: 12px; position: relative;
#       }}
#       .sidebar li::before {{
#         content: ''; position: absolute; left: 0; top: 5px;
#         width: 5px; height: 5px; border-radius: 50%;
#         background: {accent};
#       }}
#     </style>
#     </head>
#     <body>
#       <div class="header">
#         <div class="header-left">
#           <div class="avatar">{_initials(personal.get('full_name'))}</div>
#           <div>
#             <h1>{name}</h1>
#             <div class="role">{role}</div>
#           </div>
#         </div>
#         <div class="contact">{contact_html}</div>
#       </div>

#       <div class="body-grid">
#         <div class="sidebar">
#           {f'<div class="section"><h2>Education</h2>{edu_html}</div>' if edu_html else ''}
#           {f'<div class="section"><h2>Skills</h2><ul>{skills_html}</ul></div>' if skills_html else ''}
#         </div>
#         <div class="main">
#           {f'<div class="section"><h2>Professional Summary</h2><p class="summary">{summary}</p></div>' if summary else ''}
#           {f'<div class="section"><h2>Work Experience</h2>{exp_html}</div>' if exp_html else ''}
#         </div>
#       </div>
#     </body>
#     </html>
#     """

#     return HTML(string=html_content).write_pdf()


# # ==========================================
# # FASTAPI ROUTE (Fixed await issue)
# # ==========================================
# @router.get("/resume/{resume_id}")
# def download_resume_pdf(resume_id: str):   # ✅ 'async' hata diya kyunke DB sync hai
#     try:
#         # ✅ 'await' hata diya
#         resume = db.resumes.find_one({"_id": ObjectId(resume_id)})
        
#         if not resume:
#             raise HTTPException(status_code=404, detail="Resume not found")
            
#         pdf_bytes = build_resume(
#             data=resume.get("data", {}),
#             template=resume.get("template", "modern"),
#             accent=resume.get("accent_color", "#6e1736")
#         )
        
#         title = resume.get("title", "resume")
#         safe_title = "".join([c for c in title if c.isalpha() or c.isdigit() or c in (' ', '-', '_')]).strip()
        
#         return Response(
#             content=pdf_bytes,
#             media_type="application/pdf",
#             headers={
#                 "Content-Disposition": f'attachment; filename="{safe_title}.pdf"'
#             }
#         )
        
#     except Exception as e:
#         print(f"PDF Generation Error: {e}")
#         raise HTTPException(status_code=500, detail=str(e))


from fastapi import APIRouter, HTTPException
from fastapi.responses import Response
from bson import ObjectId
from io import BytesIO
from xml.sax.saxutils import escape
from weasyprint import HTML

from ..database import db

router = APIRouter(prefix="/api/pdf", tags=["PDF"])

# ==========================================
# HELPER FUNCTIONS
# ==========================================
def _esc(v):
    return escape(str(v or ""))

def _as_text(v):
    if isinstance(v, str): return v
    if isinstance(v, dict): return v.get("name") or v.get("title") or v.get("description") or ""
    return str(v) if v else ""

def _normalize_list(v):
    if isinstance(v, list): return [item for item in v if item]
    if isinstance(v, str) and v.strip(): return [v.strip()]
    return []

def _initials(name: str) -> str:
    parts = [p for p in str(name or "").split() if p]
    return "".join([p[0] for p in parts[:2]]).upper() or "CV"

def build_resume(data: dict, template: str = "modern", accent: str = "#6e1736") -> bytes:
    personal = data.get("personal", {}) or {}
    name = _esc(personal.get("full_name") or "Your Name")
    role = _esc(personal.get("professional_title") or "")
    
    contacts = [personal.get(k) for k in ["email", "phone", "address", "linkedin", "github", "portfolio"] if personal.get(k)]
    contact_html = "".join(f"<div>{_esc(c)}</div>" for c in contacts)

    # --- EXPERIENCE ---
    exp_html = ""
    for x in _normalize_list(data.get("experience")):
        if not isinstance(x, dict): continue
        bullets = ""
        resp = x.get("responsibilities", "")
        if isinstance(resp, str): resp = resp.split("\n")
        for b in (resp or []):
            if b and str(b).strip():
                bullets += f"<li>{_esc(b)}</li>"
        
        ach_text = ""
        if x.get("achievements"):
            ach_text = f'<div style="margin-top:4px; font-size:9.5px; color:#555;"><strong>Achievement:</strong> {_esc(x.get("achievements"))}</div>'

        exp_html += f"""
        <div class="entry">
          <div class="entry-head">
            <strong>{_esc(x.get('job_title',''))}</strong>
            <span class="date">{_esc(x.get('start_date',''))} – {_esc(x.get('end_date',''))}</span>
          </div>
          <div class="entry-sub">{_esc(x.get('company',''))}</div>
          {f'<p>{_esc(x.get("description",""))}</p>' if x.get('description') else ''}
          {f'<ul class="bullets">{bullets}</ul>' if bullets else ''}
          {ach_text}
        </div>"""

    # --- EDUCATION ---
    edu_html = ""
    for e in _normalize_list(data.get("education")):
        if isinstance(e, dict):
            edu_html += f"""
            <div class="edu-item">
              <div class="edu-degree">{_esc(e.get('degree',''))}</div>
              <div class="edu-inst">{_esc(e.get('institute',''))}</div>
              <div class="edu-date">{_esc(e.get('start_date',''))} {('- ' + _esc(e.get('end_date',''))) if e.get('end_date') else ''}</div>
            </div>"""

    # --- SKILLS ---
    skills_html = ""
    for s in _normalize_list(data.get("skills")):
        txt = _as_text(s)
        if txt:
            skills_html += f"<li>{_esc(txt)}</li>"

    # --- PROJECTS ---
    proj_html = ""
    for p in _normalize_list(data.get("projects")):
        if isinstance(p, dict):
            proj_html += f"""
            <div class="entry" style="margin-bottom:10px;">
              <div class="entry-head"><strong>{_esc(p.get('name',''))}</strong></div>
              {f'<p>{_esc(p.get("description",""))}</p>' if p.get('description') else ''}
            </div>"""

    summary = _esc(data.get("summary", ""))

    # --- HTML TEMPLATE (Fixed Layout) ---
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <style>
      @page {{ size: A4; margin: 0; }}
      * {{ box-sizing: border-box; }}
      body {{ 
        font-family: 'Helvetica', 'Arial', sans-serif; 
        margin: 0; padding: 0; color: #333; font-size: 11px; background: #fff; line-height: 1.5; 
      }}

      /* HEADER */
      .header {{
        background-color: {accent};
        color: white;
        padding: 30px 36px;
        display: flex; 
        justify-content: space-between; 
        align-items: center;
        border-bottom: 4px solid #d4a017;
      }}
      .header-left {{ display: flex; align-items: center; gap: 20px; }}
      .avatar {{
        width: 70px; height: 70px; border-radius: 50%;
        background: rgba(255,255,255,0.15);
        display: flex; align-items: center; justify-content: center;
        font-size: 24px; font-weight: bold; font-family: 'Georgia', serif;
        border: 2px solid rgba(255,255,255,0.3);
      }}
      .header h1 {{ margin: 0; font-size: 28px; font-family: 'Georgia', serif; font-weight: normal; }}
      .header .role {{ color: #d4a017; font-size: 11px; text-transform: uppercase; font-weight: bold; margin-top: 4px; letter-spacing: 1.5px; }}
      .contact {{ font-size: 10px; text-align: right; line-height: 1.8; color: rgba(255,255,255,0.9); }}

      /* BODY GRID (Fixed: Removed 100vh) */
      .body-grid {{ 
        display: flex; 
        width: 100%;
      }}
      .sidebar {{ 
        width: 32%; 
        background: #fafbfc; 
        padding: 24px; 
        border-right: 1px solid #eaeaea; 
        /* Height set to auto so it takes the content height only */
      }}
      .main {{ 
        width: 68%; 
        padding: 24px 30px; 
      }}

      /* HEADINGS */
      h2 {{
        color: {accent}; font-size: 11px; text-transform: uppercase;
        letter-spacing: 1.5px; margin: 0 0 12px;
        border-bottom: 2px solid #d4a017; padding-bottom: 4px;
        display: inline-block; font-family: 'Georgia', serif;
      }}
      .section {{ margin-bottom: 20px; }}

      /* EXPERIENCE */
      .entry {{ margin-bottom: 14px; page-break-inside: avoid; }}
      .entry-head {{ display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 2px; }}
      .entry-head strong {{ font-size: 12px; color: #111; font-weight: 700; }}
      .date {{ font-size: 9px; color: #555; font-weight: bold; }}
      .entry-sub {{ color: {accent}; font-size: 10.5px; font-weight: bold; margin-bottom: 4px; }}
      .entry p {{ font-size: 10px; color: #444; margin: 3px 0; }}
      .bullets {{ margin: 3px 0 0; padding-left: 16px; list-style-type: disc; }}
      .bullets li {{ font-size: 10px; color: #333; margin-bottom: 2px; }}

      /* SUMMARY */
      .summary {{ font-size: 10.5px; line-height: 1.6; color: #444; text-align: justify; }}

      /* EDUCATION */
      .edu-item {{ margin-bottom: 10px; }}
      .edu-degree {{ font-weight: bold; font-size: 11px; color: #111; }}
      .edu-inst {{ font-size: 10px; color: #555; margin-bottom: 1px; }}
      .edu-date {{ font-size: 9px; color: #888; }}

      /* SKILLS */
      .sidebar ul {{ list-style: none; padding: 0; margin: 0; }}
      .sidebar li {{
        font-size: 10px; color: #333; margin-bottom: 6px;
        padding-left: 14px; position: relative;
      }}
      .sidebar li::before {{
        content: ''; position: absolute; left: 0; top: 5px;
        width: 5px; height: 5px; border-radius: 50%;
        background: #d4a017;
        border: 1px solid {accent};
      }}
    </style>
    </head>
    <body>
      <div class="header">
        <div class="header-left">
          <div class="avatar">{_initials(personal.get('full_name'))}</div>
          <div>
            <h1>{name}</h1>
            <div class="role">{role}</div>
          </div>
        </div>
        <div class="contact">{contact_html}</div>
      </div>

      <div class="body-grid">
        <div class="sidebar">
          {f'<div class="section"><h2>Education</h2>{edu_html}</div>' if edu_html else ''}
          {f'<div class="section"><h2>Skills</h2><ul>{skills_html}</ul></div>' if skills_html else ''}
        </div>
        <div class="main">
          {f'<div class="section"><h2>Professional Summary</h2><p class="summary">{summary}</p></div>' if summary else ''}
          {f'<div class="section"><h2>Work Experience</h2>{exp_html}</div>' if exp_html else ''}
          {f'<div class="section"><h2>Projects</h2>{proj_html}</div>' if proj_html else ''}
        </div>
      </div>
    </body>
    </html>
    """

    return HTML(string=html_content).write_pdf()


# ==========================================
# FASTAPI ROUTE
# ==========================================
@router.get("/resume/{resume_id}")
def download_resume_pdf(resume_id: str):
    try:
        resume = db.resumes.find_one({"_id": ObjectId(resume_id)})
        
        if not resume:
            raise HTTPException(status_code=404, detail="Resume not found")
            
        pdf_bytes = build_resume(
            data=resume.get("data", {}),
            template=resume.get("template", "modern"),
            accent=resume.get("accent_color", "#6e1736")
        )
        
        title = resume.get("title", "resume")
        safe_title = "".join([c for c in title if c.isalpha() or c.isdigit() or c in (' ', '-', '_')]).strip()
        
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={
                "Content-Disposition": f'attachment; filename="{safe_title}.pdf"'
            }
        )
        
    except Exception as e:
        print(f"PDF Generation Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))