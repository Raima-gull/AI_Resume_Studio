# # # # from io import BytesIO
# # # # from weasyprint import HTML
# # # # from xml.sax.saxutils import escape

# # # # def _esc(v):
# # # #     return escape(str(v or ""))

# # # # def build_resume(data: dict, template: str = "modern", accent: str = "#0f5132") -> bytes:
# # # #     personal = data.get("personal", {}) or {}
# # # #     name = personal.get("full_name") or "Your Name"
# # # #     role = personal.get("professional_title") or ""
    
# # # #     contacts = [
# # # #         personal.get(k) for k in
# # # #         ["email", "phone", "address", "linkedin", "github", "portfolio"]
# # # #         if personal.get(k)
# # # #     ]
# # # #     contact_html = " | ".join([_esc(c) for c in contacts])

# # # #     # Build Experience HTML
# # # #     exp_html = ""
# # # #     for x in data.get("experience", []):
# # # #         if isinstance(x, dict):
# # # #             job = _esc(x.get("job_title", ""))
# # # #             comp = _esc(x.get("company", ""))
# # # #             date = f"{_esc(x.get('start_date', ''))} - {_esc(x.get('end_date', ''))}"
# # # #             desc = _esc(x.get("description", ""))
            
# # # #             bullets = ""
# # # #             resp = x.get("responsibilities", [])
# # # #             if isinstance(resp, str): resp = resp.split('\n')
# # # #             for b in resp:
# # # #                 if b: bullets += f"<li>{_esc(b)}</li>"
            
# # # #             exp_html += f"""
# # # #             <div style="margin-bottom: 15px;">
# # # #                 <div style="display: flex; justify-content: space-between; font-weight: bold; font-size: 12px;">
# # # #                     <span>{job}</span>
# # # #                     <span style="color: #666; font-weight: normal;">{date}</span>
# # # #                 </div>
# # # #                 <div style="color: {accent}; font-size: 11px; font-weight: bold; margin-bottom: 5px;">{comp}</div>
# # # #                 <div style="font-size: 11px; color: #444; margin-bottom: 5px;">{desc}</div>
# # # #                 <ul style="margin: 0; padding-left: 15px; font-size: 11px; color: #333;">
# # # #                     {bullets}
# # # #                 </ul>
# # # #             </div>
# # # #             """

# # # #     # Build Education HTML
# # # #     edu_html = ""
# # # #     for e in data.get("education", []):
# # # #         if isinstance(e, dict):
# # # #             deg = _esc(e.get("degree", ""))
# # # #             inst = _esc(e.get("institute", ""))
# # # #             edu_html += f"""
# # # #             <div style="margin-bottom: 10px; font-size: 11px;">
# # # #                 <div style="font-weight: bold;">{deg}</div>
# # # #                 <div style="color: #555;">{inst}</div>
# # # #             </div>
# # # #             """

# # # #     # Build Skills HTML
# # # #     skills_html = ""
# # # #     for s in data.get("skills", []):
# # # #         skill_text = s if isinstance(s, str) else (s.get("name") or "")
# # # #         if skill_text:
# # # #             skills_html += f"<li>{_esc(skill_text)}</li>"

# # # #     # Build Projects HTML
# # # #     proj_html = ""
# # # #     for p in data.get("projects", []):
# # # #         if isinstance(p, dict):
# # # #             proj_html += f"""
# # # #             <div style="margin-bottom: 10px; font-size: 11px;">
# # # #                 <div style="font-weight: bold;">{_esc(p.get('name', ''))}</div>
# # # #                 <div style="color: #444;">{_esc(p.get('description', ''))}</div>
# # # #             </div>
# # # #             """

# # # #     summary = _esc(data.get("summary", ""))

# # # #     # HTML Template (Matches your React Frontend)
# # # #     html_content = f"""
# # # #     <!DOCTYPE html>
# # # #     <html>
# # # #     <head>
# # # #     <meta charset="utf-8">
# # # #     <style>
# # # #         @page {{ margin: 0; size: letter; }}
# # # #         body {{ font-family: 'Helvetica', sans-serif; margin: 0; padding: 0; color: #333; }}
# # # #         .header {{ background-color: {accent}; color: white; padding: 30px; display: flex; justify-content: space-between; align-items: center; border-bottom: 5px solid #d4a017; }}
# # # #         .header-left {{ display: flex; align-items: center; gap: 15px; }}
# # # #         .avatar {{ width: 60px; height: 60px; border-radius: 50%; background-color: rgba(255,255,255,0.2); display: flex; align-items: center; justify-content: center; font-size: 24px; font-weight: bold; border: 2px solid rgba(255,255,255,0.4); }}
# # # #         .header h1 {{ margin: 0; font-size: 26px; }}
# # # #         .header .role {{ color: #d4a017; font-size: 14px; text-transform: uppercase; font-weight: bold; margin-top: 5px; }}
# # # #         .contact {{ font-size: 11px; text-align: right; line-height: 1.6; }}
        
# # # #         .body-grid {{ display: flex; min-height: 800px; }}
# # # #         .sidebar {{ width: 32%; background-color: #f8fafc; padding: 25px; border-right: 1px solid #e2e8f0; }}
# # # #         .main-content {{ width: 68%; padding: 25px; }}
        
# # # #         h2 {{ color: {accent}; font-size: 13px; text-transform: uppercase; border-bottom: 2px solid #d4a017; padding-bottom: 3px; display: inline-block; margin-top: 0; margin-bottom: 12px; }}
# # # #         ul {{ padding-left: 15px; margin: 0; }}
# # # #         li {{ margin-bottom: 4px; color: #444; }}
# # # #         .summary {{ font-size: 12px; line-height: 1.6; color: #444; text-align: justify; }}
# # # #     </style>
# # # #     </head>
# # # #     <body>
# # # #         <div class="header">
# # # #             <div class="header-left">
# # # #                 <div class="avatar">{name[0]}</div>
# # # #                 <div>
# # # #                     <h1>{name}</h1>
# # # #                     <div class="role">{role}</div>
# # # #                 </div>
# # # #             </div>
# # # #             <div class="contact">
# # # #                 {contact_html}
# # # #             </div>
# # # #         </div>
        
# # # #         <div class="body-grid">
# # # #             <div class="sidebar">
# # # #                 <h2>Education</h2>
# # # #                 {edu_html}
                
# # # #                 <h2>Skills</h2>
# # # #                 <ul>
# # # #                     {skills_html}
# # # #                 </ul>
# # # #             </div>
            
# # # #             <div class="main-content">
# # # #                 <h2>Professional Summary</h2>
# # # #                 <p class="summary">{summary}</p>
                
# # # #                 <h2>Work Experience</h2>
# # # #                 {exp_html}
                
# # # #                 <h2>Projects</h2>
# # # #                 {proj_html}
# # # #             </div>
# # # #         </div>
# # # #     </body>
# # # #     </html>
# # # #     """

# # # #     # Convert HTML to PDF
# # # #     pdf_bytes = HTML(string=html_content).write_pdf()
# # # #     return pdf_bytes


# # # # def build_letter(content: str) -> bytes:
# # # #     # (Yeh purana wala hi rahega, usme koi change nahi)
# # # #     from reportlab.lib.pagesizes import letter
# # # #     from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# # # #     from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    
# # # #     buf = BytesIO()
# # # #     doc = SimpleDocTemplate(buf, pagesize=letter, rightMargin=54, leftMargin=54, topMargin=54, bottomMargin=54)
# # # #     style = ParagraphStyle("Letter", fontName="Helvetica", fontSize=10.5, leading=16, spaceAfter=8)
# # # #     story = []
# # # #     for block in (content or "").split("\n\n"):
# # # #         block = block.strip()
# # # #         if block:
# # # #             story.append(Paragraph(_esc(block).replace("\n", "<br/>"), style))
# # # #             story.append(Spacer(1, 4))
# # # #     doc.build(story)
# # # #     return buf.getvalue()


# # # from io import BytesIO
# # # from xml.sax.saxutils import escape

# # # from reportlab.lib.pagesizes import letter
# # # from reportlab.lib import colors
# # # from reportlab.lib.styles import ParagraphStyle
# # # from reportlab.lib.enums import TA_LEFT, TA_RIGHT, TA_CENTER, TA_JUSTIFY
# # # from reportlab.platypus import (
# # #     SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
# # #     HRFlowable
# # # )

# # # def _hex(value, fallback="#0f5132"):
# # #     if isinstance(value, str) and value.startswith("#") and len(value) in (4, 7):
# # #         try:
# # #             return colors.HexColor(value)
# # #         except Exception:
# # #             pass
# # #     return colors.HexColor(fallback)

# # # def _mix(hex1: str, hex2: str, ratio: float = 0.5):
# # #     try:
# # #         c1 = colors.HexColor(hex1) if hex1.startswith("#") else colors.HexColor("#" + hex1)
# # #         c2 = colors.HexColor(hex2) if hex2.startswith("#") else colors.HexColor("#" + hex2)
# # #         return colors.Color(
# # #             c1.red * (1 - ratio) + c2.red * ratio,
# # #             c1.green * (1 - ratio) + c2.green * ratio,
# # #             c1.blue * (1 - ratio) + c2.blue * ratio,
# # #         )
# # #     except Exception:
# # #         return colors.HexColor("#0f5132")

# # # def _esc(v):
# # #     return escape(str(v or ""))

# # # def _normalize_list(v):
# # #     if isinstance(v, list):
# # #         return [item for item in v if item]
# # #     if isinstance(v, str) and v.strip():
# # #         return [v.strip()]
# # #     return []

# # # def _as_text(v):
# # #     if isinstance(v, str):
# # #         return v
# # #     if isinstance(v, dict):
# # #         return v.get("name") or v.get("title") or v.get("description") or ""
# # #     return str(v) if v else ""

# # # def _initials(name: str) -> str:
# # #     if not name:
# # #         return "CV"
# # #     parts = [p for p in str(name).split() if p]
# # #     return "".join([p[0] for p in parts[:2]]).upper()

# # # def build_resume(data: dict, template: str = "modern", accent: str = "#0f5132") -> bytes:
# # #     buf = BytesIO()
    
# # #     # Edge-to-edge (Zero Margin)
# # #     doc = SimpleDocTemplate(buf, pagesize=letter, rightMargin=-36, leftMargin=-36, topMargin=-36, bottomMargin=-36)

# # #     page_w, page_h = letter
# # #     accent_col = _hex(accent)
# # #     accent_light = _mix(accent, "#ffffff", 0.95)
# # #     text_dark = colors.HexColor("#111827")
# # #     text_med = colors.HexColor("#374151")
# # #     text_muted = colors.HexColor("#6b7280")
# # #     white = colors.white
# # #     gold = colors.HexColor("#d4a017")

# # #     # Styles
# # #     name_style = ParagraphStyle("Name", fontName="Helvetica-Bold", fontSize=26, leading=32)
# # #     role_style = ParagraphStyle("Role", fontName="Helvetica-Bold", fontSize=12, leading=16)
# # #     contact_style = ParagraphStyle("Contact", fontName="Helvetica", fontSize=9, leading=14)
    
# # #     block_title = ParagraphStyle("BlockTitle", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=accent_col, spaceBefore=10, spaceAfter=4)
# # #     body_style = ParagraphStyle("Body", fontName="Helvetica", fontSize=10, leading=14, textColor=text_med, spaceAfter=4)
# # #     entry_title = ParagraphStyle("EntryTitle", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=text_dark, spaceAfter=2)
# # #     entry_sub = ParagraphStyle("EntrySub", fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=accent_col, spaceAfter=2)
# # #     entry_date = ParagraphStyle("EntryDate", fontName="Helvetica-Bold", fontSize=9, leading=13, textColor=text_muted, alignment=TA_RIGHT)
# # #     bullet_style = ParagraphStyle("Bullet", fontName="Helvetica", fontSize=10, leading=14, textColor=text_med, leftIndent=10, spaceAfter=3)
# # #     summary_style = ParagraphStyle("Summary", fontName="Helvetica", fontSize=10, leading=15, textColor=text_med, alignment=TA_JUSTIFY)

# # #     def block(title, elements):
# # #         if not elements:
# # #             return []
# # #         return [Paragraph(_esc(title.upper()), block_title), HRFlowable(width="100%", thickness=1.5, color=accent_col, spaceBefore=2, spaceAfter=8)] + elements + [Spacer(1, 10)]

# # #     def render_entry(item, etype):
# # #         if not isinstance(item, dict):
# # #             return []
        
# # #         title = item.get("job_title") or item.get("degree") or item.get("name") or ""
# # #         sub = item.get("company") or item.get("institute") or ""
# # #         dates = " - ".join(filter(None, [item.get("start_date"), item.get("end_date") or item.get("issue_date")]))
        
# # #         left_cell = []
# # #         if title: left_cell.append(Paragraph(_esc(title), entry_title))
# # #         if sub and etype in ("experience", "education"): left_cell.append(Paragraph(_esc(sub), entry_sub))

# # #         if dates:
# # #             row = Table([[left_cell, Paragraph(_esc(dates), entry_date)]], colWidths=["75%", "25%"])
# # #             row.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
# # #             out = [row]
# # #         else:
# # #             out = left_cell

# # #         if etype == "projects" and item.get("description"):
# # #             out.append(Paragraph(_esc(item["description"]), body_style))

# # #         bullets = []
# # #         for key in ("responsibilities", "achievements"):
# # #             val = item.get(key)
# # #             if val:
# # #                 if isinstance(val, list): bullets.extend(val)
# # #                 else: bullets.append(val)

# # #         if bullets:
# # #             for b in bullets:
# # #                 out.append(Paragraph(f"<font color='{accent}'>&#8226;</font> {_esc(_as_text(b))}", bullet_style))

# # #         out.append(Spacer(1, 8))
# # #         return out

# # #     personal = data.get("personal", {}) or {}
# # #     tech_kws = ["html", "css", "js", "javascript", "react", "node", "python", "java", "sql", "git", "office", "excel", "figma", "sketch", "computer", "teaching"]
    
# # #     tech_skills, soft_skills = [], []
# # #     for s in _normalize_list(data.get("skills")):
# # #         if any(k in _as_text(s).lower() for k in tech_kws): tech_skills.append(s)
# # #         else: soft_skills.append(s)
# # #     soft_skills.extend(_normalize_list(data.get("achievements")))

# # #     name_txt = personal.get("full_name") or "Your Name"
# # #     role_txt = personal.get("professional_title") or ""
# # #     contacts = [personal.get(k) for k in ["email", "phone", "address", "linkedin", "github", "portfolio"] if personal.get(k)]

# # #     education = _normalize_list(data.get("education"))
# # #     experience = _normalize_list(data.get("experience"))
# # #     projects = _normalize_list(data.get("projects"))

# # #     story = []

# # #     # =========================================
# # #     # 1. MODERN
# # #     # =========================================
# # #     if template == "modern":
# # #         avatar_style = ParagraphStyle("Avatar", fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=white, alignment=TA_CENTER)
# # #         avatar_cell = Table([[Paragraph(_initials(name_txt), avatar_style)]], colWidths=[64], rowHeights=[64])
# # #         avatar_cell.setStyle(TableStyle([("BACKGROUND", (0,0),(-1,-1), _mix(accent, "#ffffff", 0.2)), ("VALIGN",(0,0),(-1,-1),"MIDDLE"), ("ALIGN",(0,0),(-1,-1),"CENTER"), ("LEFTPADDING",(0,0),(-1,-1),0), ("RIGHTPADDING",(0,0),(-1,-1),0), ("TOPPADDING",(0,0),(-1,-1),0), ("BOTTOMPADDING",(0,0),(-1,-1),0)]))

# # #         name_block = [
# # #             Paragraph(_esc(name_txt), ParagraphStyle("NameMod", parent=name_style, textColor=white, spaceAfter=4)), 
# # #             Paragraph(_esc(role_txt.upper()), ParagraphStyle("RoleMod", parent=role_style, textColor=gold))
# # #         ]
# # #         header_left = Table([[avatar_cell, name_block]], colWidths=[80, None])
# # #         header_left.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (0,0), 10), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 0)]))

# # #         contact_block = [Paragraph(_esc(c), ParagraphStyle("C", parent=contact_style, textColor=white, alignment=TA_RIGHT)) for c in contacts]
        
# # #         header_table = Table([[header_left, contact_block]], colWidths=[page_w * 0.6, page_w * 0.4])
# # #         header_table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), accent_col), ("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("LEFTPADDING", (0,0), (-1,-1), 30), ("RIGHTPADDING", (0,0), (-1,-1), 30), ("TOPPADDING", (0,0), (-1,-1), 30), ("BOTTOMPADDING", (0,0), (-1,-1), 30)]))

# # #         left_flow = []
# # #         edu_elements = []
# # #         for e in education:
# # #             if isinstance(e, dict):
# # #                 if e.get("degree"): edu_elements.append(Paragraph(_esc(e["degree"]), entry_title))
# # #                 if e.get("institute"): edu_elements.append(Paragraph(_esc(e["institute"]), ParagraphStyle("edusub", fontName="Helvetica", fontSize=9, textColor=text_med, spaceAfter=6)))
# # #         if edu_elements: left_flow.extend(block("Education", edu_elements))
# # #         if tech_skills: left_flow.extend(block("Skills", [Paragraph(f"<font color='{accent}'>&#8226;</font> {_esc(_as_text(s))}", bullet_style) for s in tech_skills]))
# # #         if soft_skills: left_flow.extend(block("Strengths", [Paragraph(f"<font color='{accent}'>&#8226;</font> {_esc(_as_text(s))}", bullet_style) for s in soft_skills]))

# # #         right_flow = []
# # #         if data.get("summary"): right_flow.extend(block("Professional Summary", [Paragraph(_esc(data["summary"]), summary_style)]))
# # #         if experience: right_flow.extend(block("Work Experience", [f for x in experience for f in render_entry(x, "experience")]))
# # #         if projects: right_flow.extend(block("Projects", [f for x in projects for f in render_entry(x, "projects")]))

# # #         body_table = Table([[left_flow, right_flow]], colWidths=[page_w * 0.35, page_w * 0.65])
# # #         body_table.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"), ("BACKGROUND", (0,0), (0,0), accent_light), ("LEFTPADDING", (0,0), (0,0), 30), ("RIGHTPADDING", (0,0), (0,0), 20), ("LEFTPADDING", (1,0), (1,0), 30), ("RIGHTPADDING", (1,0), (1,0), 30), ("TOPPADDING", (0,0), (-1,-1), 30), ("BOTTOMPADDING", (0,0), (-1,-1), 30), ("LINEBEFORE", (1,0), (1,0), 1, colors.HexColor("#e5e7eb"))]))
        
# # #         story = [header_table, body_table]

# # #     # =========================================
# # #     # 2. MINIMAL
# # #     # =========================================
# # #     elif template == "minimal":
# # #         min_name = ParagraphStyle("MinName", fontName="Helvetica", fontSize=32, leading=38, textColor=colors.HexColor("#111"), spaceAfter=10)
# # #         min_role = ParagraphStyle("MinRole", fontName="Helvetica", fontSize=12, leading=16, textColor=colors.HexColor("#666"), spaceAfter=10)
# # #         min_contact = ParagraphStyle("MinContact", fontName="Helvetica", fontSize=10, leading=14, textColor=colors.HexColor("#888"))
# # #         min_head = ParagraphStyle("MinHead", fontName="Helvetica-Bold", fontSize=10, leading=14, textColor=colors.HexColor("#999"), spaceAfter=5)

# # #         story.append(Spacer(1, 40))
# # #         story.append(Paragraph(_esc(name_txt), min_name))
# # #         story.append(Paragraph(_esc(role_txt.upper()), min_role))
# # #         story.append(Paragraph(" • ".join([_esc(c) for c in contacts]), min_contact))
# # #         story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#111"), spaceBefore=20, spaceAfter=20))

# # #         def min_section(title, content_flow):
# # #             if not content_flow: return []
# # #             t = Table([[Paragraph(_esc(title.upper()), min_head), content_flow]], colWidths=[120, None])
# # #             t.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"), ("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 0), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 15)]))
# # #             return [t]

# # #         if data.get("summary"): story.extend(min_section("Profile", [Paragraph(_esc(data["summary"]), body_style)]))
# # #         if experience: story.extend(min_section("Experience", [f for x in experience for f in render_entry(x, "experience")]))
# # #         if education: story.extend(min_section("Education", [f for x in education for f in render_entry(x, "education")]))
# # #         if tech_skills: story.extend(min_section("Skills", [Paragraph(_esc(", ".join([_as_text(s) for s in tech_skills])), body_style)]))

# # #         wrapper = Table([[story]], colWidths=[page_w])
# # #         wrapper.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 50), ("RIGHTPADDING", (0,0), (-1,-1), 50), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 0)]))
# # #         story = [wrapper]

# # #     # =========================================
# # #     # 3. CORPORATE
# # #     # =========================================
# # #     elif template == "corporate":
# # #         corp_name = ParagraphStyle("CorpName", fontName="Helvetica-Bold", fontSize=34, leading=40, textColor=white, spaceAfter=5)
# # #         corp_role = ParagraphStyle("CorpRole", fontName="Helvetica", fontSize=16, leading=20, textColor=white, spaceAfter=15)
# # #         corp_contact = ParagraphStyle("CorpContact", fontName="Helvetica", fontSize=10, leading=14, textColor=colors.HexColor("#e2e8f0"))
        
# # #         header_block = [Paragraph(_esc(name_txt), corp_name), Paragraph(_esc(role_txt), corp_role), Paragraph(" | ".join([_esc(c) for c in contacts]), corp_contact)]
# # #         header_table = Table([[header_block]], colWidths=[page_w])
# # #         header_table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), accent_col), ("LEFTPADDING", (0,0), (-1,-1), 40), ("RIGHTPADDING", (0,0), (-1,-1), 40), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

# # #         corp_head = ParagraphStyle("CorpHead", fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=accent_col, spaceBefore=15, spaceAfter=10)
# # #         def corp_section(title, content_flow):
# # #             if not content_flow: return []
# # #             return [Paragraph(_esc(title.upper()), corp_head), HRFlowable(width="100%", thickness=2, color=accent_col, spaceAfter=10)] + content_flow

# # #         body_flow = []
# # #         if data.get("summary"): body_flow.extend(corp_section("Executive Summary", [Paragraph(_esc(data["summary"]), summary_style)]))
# # #         if experience: body_flow.extend(corp_section("Professional Experience", [f for x in experience for f in render_entry(x, "experience")]))
# # #         if education: body_flow.extend(corp_section("Education", [f for x in education for f in render_entry(x, "education")]))
        
# # #         tags = " &nbsp; ".join([f"<font color='{accent}'><b>{_esc(_as_text(s))}</b></font>" for s in tech_skills])
# # #         if tags: body_flow.extend(corp_section("Core Competencies", [Paragraph(tags, body_style)]))

# # #         body_table = Table([[body_flow]], colWidths=[page_w])
# # #         body_table.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 40), ("RIGHTPADDING", (0,0), (-1,-1), 40), ("TOPPADDING", (0,0), (-1,-1), 20), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

# # #         story = [header_table, body_table]

# # #     # =========================================
# # #     # 4. CREATIVE
# # #     # =========================================
# # #     elif template == "creative":
# # #         side_name = ParagraphStyle("SideName", fontName="Helvetica-Bold", fontSize=24, leading=28, textColor=accent_col, spaceAfter=5)
# # #         side_role = ParagraphStyle("SideRole", fontName="Helvetica", fontSize=12, leading=16, textColor=text_muted, spaceAfter=30)
# # #         side_contact = ParagraphStyle("SideContact", fontName="Helvetica", fontSize=10, leading=14, textColor=text_med, spaceAfter=8)
        
# # #         side_flow = [Paragraph(_esc(name_txt), side_name), Paragraph(_esc(role_txt), side_role)]
# # #         for c in contacts: side_flow.append(Paragraph(_esc(c), side_contact))
        
# # #         side_head = ParagraphStyle("SideHead", fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=accent_col, spaceBefore=20, spaceAfter=8)
# # #         if tech_skills:
# # #             side_flow.append(Paragraph("SKILLS", side_head))
# # #             for s in tech_skills: side_flow.append(Paragraph(f"• {_esc(_as_text(s))}", body_style))

# # #         side_table = Table([[side_flow]], colWidths=[page_w * 0.35])
# # #         side_table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), _mix(accent, "#ffffff", 0.95)), ("LEFTPADDING", (0,0), (-1,-1), 30), ("RIGHTPADDING", (0,0), (-1,-1), 20), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

# # #         main_head = ParagraphStyle("MainHead", fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=accent_col, spaceBefore=15, spaceAfter=10)
# # #         main_flow = []
# # #         if data.get("summary"): main_flow.extend([Paragraph("ABOUT ME", main_head), Paragraph(_esc(data["summary"]), body_style)])
# # #         if experience: main_flow.extend([Paragraph("EXPERIENCE", main_head)] + [f for x in experience for f in render_entry(x, "experience")])
# # #         if projects: main_flow.extend([Paragraph("PROJECTS", main_head)] + [f for x in projects for f in render_entry(x, "projects")])

# # #         main_table = Table([[main_flow]], colWidths=[page_w * 0.65])
# # #         main_table.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 30), ("RIGHTPADDING", (0,0), (-1,-1), 30), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

# # #         story = [Table([[side_table, main_table]], colWidths=[page_w * 0.35, page_w * 0.65])]

# # #     # =========================================
# # #     # 5. TECHNICAL
# # #     # =========================================
# # #     elif template == "technical":
# # #         tech_name = ParagraphStyle("TechName", fontName="Courier-Bold", fontSize=28, leading=34, textColor=colors.HexColor("#111"), spaceAfter=5)
# # #         tech_role = ParagraphStyle("TechRole", fontName="Courier", fontSize=13, leading=16, textColor=colors.HexColor("#666"), spaceAfter=10)
# # #         tech_contact = ParagraphStyle("TechContact", fontName="Courier", fontSize=10, leading=14, textColor=colors.HexColor("#888"))
# # #         tech_head = ParagraphStyle("TechHead", fontName="Courier-Bold", fontSize=12, leading=16, textColor=colors.HexColor("#111"), spaceBefore=15, spaceAfter=10, backColor=colors.HexColor("#e5e7eb"), borderPadding=4)

# # #         body_flow = []
# # #         body_flow.extend([Paragraph(_esc(name_txt), tech_name), Paragraph(_esc(role_txt), tech_role), Paragraph(" / ".join([_esc(c) for c in contacts]), tech_contact)])
# # #         body_flow.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor("#111"), dash=[5,5], spaceBefore=15, spaceAfter=15))

# # #         def tech_section(title, content_flow):
# # #             if not content_flow: return []
# # #             return [Paragraph(f"// {title}", tech_head)] + content_flow

# # #         if data.get("summary"): body_flow.extend(tech_section("PROFILE", [Paragraph(_esc(data["summary"]), body_style)]))
# # #         if experience: body_flow.extend(tech_section("EXPERIENCE", [f for x in experience for f in render_entry(x, "experience")]))
        
# # #         tags = " &nbsp; ".join([f"<font color='#111'><b>{_esc(_as_text(s))}</b></font>" for s in tech_skills])
# # #         if tags: body_flow.extend(tech_section("TECH STACK", [Paragraph(tags, body_style)]))

# # #         wrapper = Table([[body_flow]], colWidths=[page_w])
# # #         wrapper.setStyle(TableStyle([("BOX", (0,0), (-1,-1), 2, colors.HexColor("#111")), ("LEFTPADDING", (0,0), (-1,-1), 40), ("RIGHTPADDING", (0,0), (-1,-1), 40), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))
# # #         story = [Spacer(1, 20), wrapper]

# # #     # =========================================
# # #     # 6. ELEGANT
# # #     # =========================================
# # #     else:
# # #         eleg_name = ParagraphStyle("ElegName", fontName="Times-Bold", fontSize=34, leading=40, textColor=colors.HexColor("#111"), alignment=TA_CENTER, spaceAfter=10)
# # #         eleg_role = ParagraphStyle("ElegRole", fontName="Times-Roman", fontSize=14, leading=18, textColor=colors.HexColor("#666"), alignment=TA_CENTER, spaceAfter=10)
# # #         eleg_contact = ParagraphStyle("ElegContact", fontName="Times-Roman", fontSize=11, leading=15, textColor=colors.HexColor("#888"), alignment=TA_CENTER, spaceAfter=20)
# # #         eleg_head = ParagraphStyle("ElegHead", fontName="Times-Bold", fontSize=14, leading=18, textColor=colors.HexColor("#111"), alignment=TA_CENTER, spaceBefore=20, spaceAfter=10)

# # #         story.append(Spacer(1, 30))
# # #         story.append(Paragraph(_esc(name_txt), eleg_name))
# # #         story.append(Paragraph(_esc(role_txt.upper()), eleg_role))
# # #         story.append(Paragraph(" · ".join([_esc(c) for c in contacts]), eleg_contact))
# # #         story.append(HRFlowable(width="80%", thickness=1, color=colors.HexColor("#111"), spaceAfter=20))

# # #         def eleg_section(title, content_flow):
# # #             if not content_flow: return []
# # #             return [Paragraph(_esc(title.upper()), eleg_head), HRFlowable(width="30%", thickness=1, color=colors.HexColor("#d1d5db"), spaceAfter=10)] + content_flow

# # #         if data.get("summary"): story.extend(eleg_section("Profile", [Paragraph(_esc(data["summary"]), ParagraphStyle("ElegP", parent=summary_style, alignment=TA_JUSTIFY))]))
# # #         if experience: story.extend(eleg_section("Experience", [f for x in experience for f in render_entry(x, "experience")]))
# # #         if education: story.extend(eleg_section("Education", [f for x in education for f in render_entry(x, "education")]))

# # #         wrapper = Table([[story]], colWidths=[page_w])
# # #         wrapper.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 60), ("RIGHTPADDING", (0,0), (-1,-1), 60), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))
# # #         story = [wrapper]

# # #     doc.build(story)
# # #     return buf.getvalue()

# # # def build_letter(content: str) -> bytes:
# # #     buf = BytesIO()
# # #     doc = SimpleDocTemplate(buf, pagesize=letter, rightMargin=54, leftMargin=54, topMargin=54, bottomMargin=54)
# # #     style = ParagraphStyle("Letter", fontName="Helvetica", fontSize=10.5, leading=16, spaceAfter=8)
# # #     story = []
# # #     for block in (content or "").split("\n\n"):
# # #         block = block.strip()
# # #         if block:
# # #             story.append(Paragraph(_esc(block).replace("\n", "<br/>"), style))
# # #             story.append(Spacer(1, 4))
# # #     doc.build(story)
# # #     return buf.getvalue()

# # from io import BytesIO
# # from xml.sax.saxutils import escape

# # from reportlab.lib.pagesizes import letter
# # from reportlab.lib import colors
# # from reportlab.lib.styles import ParagraphStyle
# # from reportlab.lib.enums import TA_LEFT, TA_RIGHT, TA_CENTER, TA_JUSTIFY
# # from reportlab.platypus import (
# #     SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
# #     HRFlowable, Frame, PageTemplate, BaseDocTemplate
# # )

# # def _hex(value, fallback="#0f5132"):
# #     if isinstance(value, str) and value.startswith("#") and len(value) in (4, 7):
# #         try:
# #             return colors.HexColor(value)
# #         except Exception:
# #             pass
# #     return colors.HexColor(fallback)

# # def _mix(hex1: str, hex2: str, ratio: float = 0.5):
# #     try:
# #         c1 = colors.HexColor(hex1) if hex1.startswith("#") else colors.HexColor("#" + hex1)
# #         c2 = colors.HexColor(hex2) if hex2.startswith("#") else colors.HexColor("#" + hex2)
# #         return colors.Color(
# #             c1.red * (1 - ratio) + c2.red * ratio,
# #             c1.green * (1 - ratio) + c2.green * ratio,
# #             c1.blue * (1 - ratio) + c2.blue * ratio,
# #         )
# #     except Exception:
# #         return colors.HexColor("#0f5132")

# # def _esc(v):
# #     return escape(str(v or ""))

# # def _normalize_list(v):
# #     if isinstance(v, list):
# #         return [item for item in v if item]
# #     if isinstance(v, str) and v.strip():
# #         return [v.strip()]
# #     return []

# # def _as_text(v):
# #     if isinstance(v, str):
# #         return v
# #     if isinstance(v, dict):
# #         return v.get("name") or v.get("title") or v.get("description") or ""
# #     return str(v) if v else ""

# # def _initials(name: str) -> str:
# #     if not name:
# #         return "CV"
# #     parts = [p for p in str(name).split() if p]
# #     return "".join([p[0] for p in parts[:2]]).upper()

# # class SinglePageDoc(BaseDocTemplate):
# #     def __init__(self, filename, **kw):
# #         BaseDocTemplate.__init__(self, filename, **kw)
# #         frame = Frame(
# #             self.leftMargin, self.bottomMargin, self.width, self.height, 
# #             id='normal',
# #             leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0
# #         )
# #         template = PageTemplate(id='one_page', frames=[frame])
# #         self.addPageTemplates([template])

# # def build_resume(data: dict, template: str = "modern", accent: str = "#0f5132") -> bytes:
# #     buf = BytesIO()
# #     doc = SinglePageDoc(buf, pagesize=letter, rightMargin=-36, leftMargin=-36, topMargin=-36, bottomMargin=-36)

# #     page_w, page_h = letter
# #     accent_col = _hex(accent)
# #     accent_light = _mix(accent, "#ffffff", 0.95)
# #     text_dark = colors.HexColor("#111827")
# #     text_med = colors.HexColor("#374151")
# #     text_muted = colors.HexColor("#6b7280")
# #     white = colors.white
# #     gold = colors.HexColor("#d4a017")

# #     # Styles
# #     name_style = ParagraphStyle("Name", fontName="Helvetica-Bold", fontSize=26, leading=32)
# #     role_style = ParagraphStyle("Role", fontName="Helvetica-Bold", fontSize=12, leading=16)
# #     contact_style = ParagraphStyle("Contact", fontName="Helvetica", fontSize=9, leading=14)
    
# #     block_title = ParagraphStyle("BlockTitle", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=accent_col, spaceBefore=10, spaceAfter=4)
# #     body_style = ParagraphStyle("Body", fontName="Helvetica", fontSize=10, leading=14, textColor=text_med, spaceAfter=4)
# #     entry_title = ParagraphStyle("EntryTitle", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=text_dark, spaceAfter=2)
# #     entry_sub = ParagraphStyle("EntrySub", fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=accent_col, spaceAfter=2)
# #     entry_date = ParagraphStyle("EntryDate", fontName="Helvetica-Bold", fontSize=9, leading=13, textColor=text_muted, alignment=TA_RIGHT)
# #     bullet_style = ParagraphStyle("Bullet", fontName="Helvetica", fontSize=10, leading=14, textColor=text_med, leftIndent=10, spaceAfter=3)
# #     summary_style = ParagraphStyle("Summary", fontName="Helvetica", fontSize=10, leading=15, textColor=text_med, alignment=TA_JUSTIFY)

# #     def block(title, elements):
# #         if not elements:
# #             return []
# #         return [Paragraph(_esc(title.upper()), block_title), HRFlowable(width="100%", thickness=1.5, color=accent_col, spaceBefore=2, spaceAfter=8)] + elements + [Spacer(1, 10)]

# #     def render_entry(item, etype):
# #         if not isinstance(item, dict):
# #             return []
        
# #         title = item.get("job_title") or item.get("degree") or item.get("name") or ""
# #         sub = item.get("company") or item.get("institute") or ""
# #         dates = " - ".join(filter(None, [item.get("start_date"), item.get("end_date") or item.get("issue_date")]))
        
# #         left_cell = []
# #         if title: left_cell.append(Paragraph(_esc(title), entry_title))
# #         if sub and etype in ("experience", "education"): left_cell.append(Paragraph(_esc(sub), entry_sub))

# #         if dates:
# #             row = Table([[left_cell, Paragraph(_esc(dates), entry_date)]], colWidths=["75%", "25%"])
# #             row.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
# #             out = [row]
# #         else:
# #             out = left_cell

# #         if etype == "projects" and item.get("description"):
# #             out.append(Paragraph(_esc(item["description"]), body_style))

# #         bullets = []
# #         for key in ("responsibilities", "achievements"):
# #             val = item.get(key)
# #             if val:
# #                 if isinstance(val, list): bullets.extend(val)
# #                 else: bullets.append(val)

# #         if bullets:
# #             for b in bullets:
# #                 out.append(Paragraph(f"<font color='{accent}'>&#8226;</font> {_esc(_as_text(b))}", bullet_style))

# #         out.append(Spacer(1, 8))
# #         return out

# #     personal = data.get("personal", {}) or {}
# #     tech_kws = ["html", "css", "js", "javascript", "react", "node", "python", "java", "sql", "git", "office", "excel", "figma", "sketch", "computer", "teaching"]
    
# #     tech_skills, soft_skills = [], []
# #     for s in _normalize_list(data.get("skills")):
# #         if any(k in _as_text(s).lower() for k in tech_kws): tech_skills.append(s)
# #         else: soft_skills.append(s)
# #     soft_skills.extend(_normalize_list(data.get("achievements")))

# #     name_txt = personal.get("full_name") or "Your Name"
# #     role_txt = personal.get("professional_title") or ""
# #     contacts = [personal.get(k) for k in ["email", "phone", "address", "linkedin", "github", "portfolio"] if personal.get(k)]

# #     education = _normalize_list(data.get("education"))
# #     experience = _normalize_list(data.get("experience"))
# #     projects = _normalize_list(data.get("projects"))

# #     story = []

# #     if template == "modern":
# #         avatar_style = ParagraphStyle("Avatar", fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=white, alignment=TA_CENTER)
# #         avatar_cell = Table([[Paragraph(_initials(name_txt), avatar_style)]], colWidths=[64], rowHeights=[64])
# #         avatar_cell.setStyle(TableStyle([("BACKGROUND", (0,0),(-1,-1), _mix(accent, "#ffffff", 0.2)), ("VALIGN",(0,0),(-1,-1),"MIDDLE"), ("ALIGN",(0,0),(-1,-1),"CENTER"), ("LEFTPADDING",(0,0),(-1,-1),0), ("RIGHTPADDING",(0,0),(-1,-1),0), ("TOPPADDING",(0,0),(-1,-1),0), ("BOTTOMPADDING",(0,0),(-1,-1),0)]))

# #         name_block = [
# #             Paragraph(_esc(name_txt), ParagraphStyle("NameMod", parent=name_style, textColor=white, spaceAfter=4)), 
# #             Paragraph(_esc(role_txt.upper()), ParagraphStyle("RoleMod", parent=role_style, textColor=gold))
# #         ]
# #         header_left = Table([[avatar_cell, name_block]], colWidths=[80, None])
# #         header_left.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (0,0), 10), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 0)]))

# #         contact_block = [Paragraph(_esc(c), ParagraphStyle("C", parent=contact_style, textColor=white, alignment=TA_RIGHT)) for c in contacts]
        
# #         header_table = Table([[header_left, contact_block]], colWidths=[page_w * 0.6, page_w * 0.4])
# #         header_table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), accent_col), ("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("LEFTPADDING", (0,0), (-1,-1), 30), ("RIGHTPADDING", (0,0), (-1,-1), 30), ("TOPPADDING", (0,0), (-1,-1), 30), ("BOTTOMPADDING", (0,0), (-1,-1), 30)]))

# #         left_flow = []
# #         edu_elements = []
# #         for e in education:
# #             if isinstance(e, dict):
# #                 if e.get("degree"): edu_elements.append(Paragraph(_esc(e["degree"]), entry_title))
# #                 if e.get("institute"): edu_elements.append(Paragraph(_esc(e["institute"]), ParagraphStyle("edusub", fontName="Helvetica", fontSize=9, textColor=text_med, spaceAfter=6)))
# #         if edu_elements: left_flow.extend(block("Education", edu_elements))
# #         if tech_skills: left_flow.extend(block("Skills", [Paragraph(f"<font color='{accent}'>&#8226;</font> {_esc(_as_text(s))}", bullet_style) for s in tech_skills]))
# #         if soft_skills: left_flow.extend(block("Strengths", [Paragraph(f"<font color='{accent}'>&#8226;</font> {_esc(_as_text(s))}", bullet_style) for s in soft_skills]))

# #         right_flow = []
# #         if data.get("summary"): right_flow.extend(block("Professional Summary", [Paragraph(_esc(data["summary"]), summary_style)]))
# #         if experience: right_flow.extend(block("Work Experience", [f for x in experience for f in render_entry(x, "experience")]))
# #         if projects: right_flow.extend(block("Projects", [f for x in projects for f in render_entry(x, "projects")]))

# #         body_table = Table([[left_flow, right_flow]], colWidths=[page_w * 0.35, page_w * 0.65])
# #         body_table.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"), ("BACKGROUND", (0,0), (0,0), accent_light), ("LEFTPADDING", (0,0), (0,0), 30), ("RIGHTPADDING", (0,0), (0,0), 20), ("LEFTPADDING", (1,0), (1,0), 30), ("RIGHTPADDING", (1,0), (1,0), 30), ("TOPPADDING", (0,0), (-1,-1), 30), ("BOTTOMPADDING", (0,0), (-1,-1), 30), ("LINEBEFORE", (1,0), (1,0), 1, colors.HexColor("#e5e7eb"))]))
        
# #         story = [header_table, body_table]

# #     elif template == "minimal":
# #         min_name = ParagraphStyle("MinName", fontName="Helvetica", fontSize=32, leading=38, textColor=colors.HexColor("#111"), spaceAfter=10)
# #         min_role = ParagraphStyle("MinRole", fontName="Helvetica", fontSize=12, leading=16, textColor=colors.HexColor("#666"), spaceAfter=10)
# #         min_contact = ParagraphStyle("MinContact", fontName="Helvetica", fontSize=10, leading=14, textColor=colors.HexColor("#888"))
# #         min_head = ParagraphStyle("MinHead", fontName="Helvetica-Bold", fontSize=10, leading=14, textColor=colors.HexColor("#999"), spaceAfter=5)

# #         story.append(Spacer(1, 40))
# #         story.append(Paragraph(_esc(name_txt), min_name))
# #         story.append(Paragraph(_esc(role_txt.upper()), min_role))
# #         story.append(Paragraph(" • ".join([_esc(c) for c in contacts]), min_contact))
# #         story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#111"), spaceBefore=20, spaceAfter=20))

# #         def min_section(title, content_flow):
# #             if not content_flow: return []
# #             t = Table([[Paragraph(_esc(title.upper()), min_head), content_flow]], colWidths=[120, None])
# #             t.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"), ("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 0), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 15)]))
# #             return [t]

# #         if data.get("summary"): story.extend(min_section("Profile", [Paragraph(_esc(data["summary"]), body_style)]))
# #         if experience: story.extend(min_section("Experience", [f for x in experience for f in render_entry(x, "experience")]))
# #         if education: story.extend(min_section("Education", [f for x in education for f in render_entry(x, "education")]))
# #         if tech_skills: story.extend(min_section("Skills", [Paragraph(_esc(", ".join([_as_text(s) for s in tech_skills])), body_style)]))

# #         wrapper = Table([[story]], colWidths=[page_w])
# #         wrapper.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 50), ("RIGHTPADDING", (0,0), (-1,-1), 50), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 0)]))
# #         story = [wrapper]

# #     elif template == "corporate":
# #         corp_name = ParagraphStyle("CorpName", fontName="Helvetica-Bold", fontSize=34, leading=40, textColor=white, spaceAfter=5)
# #         corp_role = ParagraphStyle("CorpRole", fontName="Helvetica", fontSize=16, leading=20, textColor=white, spaceAfter=15)
# #         corp_contact = ParagraphStyle("CorpContact", fontName="Helvetica", fontSize=10, leading=14, textColor=colors.HexColor("#e2e8f0"))
        
# #         header_block = [Paragraph(_esc(name_txt), corp_name), Paragraph(_esc(role_txt), corp_role), Paragraph(" | ".join([_esc(c) for c in contacts]), corp_contact)]
# #         header_table = Table([[header_block]], colWidths=[page_w])
# #         header_table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), accent_col), ("LEFTPADDING", (0,0), (-1,-1), 40), ("RIGHTPADDING", (0,0), (-1,-1), 40), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

# #         corp_head = ParagraphStyle("CorpHead", fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=accent_col, spaceBefore=15, spaceAfter=10)
# #         def corp_section(title, content_flow):
# #             if not content_flow: return []
# #             return [Paragraph(_esc(title.upper()), corp_head), HRFlowable(width="100%", thickness=2, color=accent_col, spaceAfter=10)] + content_flow

# #         body_flow = []
# #         if data.get("summary"): body_flow.extend(corp_section("Executive Summary", [Paragraph(_esc(data["summary"]), summary_style)]))
# #         if experience: body_flow.extend(corp_section("Professional Experience", [f for x in experience for f in render_entry(x, "experience")]))
# #         if education: body_flow.extend(corp_section("Education", [f for x in education for f in render_entry(x, "education")]))
        
# #         tags = " &nbsp; ".join([f"<font color='{accent}'><b>{_esc(_as_text(s))}</b></font>" for s in tech_skills])
# #         if tags: body_flow.extend(corp_section("Core Competencies", [Paragraph(tags, body_style)]))

# #         body_table = Table([[body_flow]], colWidths=[page_w])
# #         body_table.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 40), ("RIGHTPADDING", (0,0), (-1,-1), 40), ("TOPPADDING", (0,0), (-1,-1), 20), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

# #         story = [header_table, body_table]

# #     elif template == "creative":
# #         side_name = ParagraphStyle("SideName", fontName="Helvetica-Bold", fontSize=24, leading=28, textColor=accent_col, spaceAfter=5)
# #         side_role = ParagraphStyle("SideRole", fontName="Helvetica", fontSize=12, leading=16, textColor=text_muted, spaceAfter=30)
# #         side_contact = ParagraphStyle("SideContact", fontName="Helvetica", fontSize=10, leading=14, textColor=text_med, spaceAfter=8)
        
# #         side_flow = [Paragraph(_esc(name_txt), side_name), Paragraph(_esc(role_txt), side_role)]
# #         for c in contacts: side_flow.append(Paragraph(_esc(c), side_contact))
        
# #         side_head = ParagraphStyle("SideHead", fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=accent_col, spaceBefore=20, spaceAfter=8)
# #         if tech_skills:
# #             side_flow.append(Paragraph("SKILLS", side_head))
# #             for s in tech_skills: side_flow.append(Paragraph(f"• {_esc(_as_text(s))}", body_style))

# #         side_table = Table([[side_flow]], colWidths=[page_w * 0.35])
# #         side_table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), _mix(accent, "#ffffff", 0.95)), ("LEFTPADDING", (0,0), (-1,-1), 30), ("RIGHTPADDING", (0,0), (-1,-1), 20), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

# #         main_head = ParagraphStyle("MainHead", fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=accent_col, spaceBefore=15, spaceAfter=10)
# #         main_flow = []
# #         if data.get("summary"): main_flow.extend([Paragraph("ABOUT ME", main_head), Paragraph(_esc(data["summary"]), body_style)])
# #         if experience: main_flow.extend([Paragraph("EXPERIENCE", main_head)] + [f for x in experience for f in render_entry(x, "experience")])
# #         if projects: main_flow.extend([Paragraph("PROJECTS", main_head)] + [f for x in projects for f in render_entry(x, "projects")])

# #         main_table = Table([[main_flow]], colWidths=[page_w * 0.65])
# #         main_table.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 30), ("RIGHTPADDING", (0,0), (-1,-1), 30), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

# #         story = [Table([[side_table, main_table]], colWidths=[page_w * 0.35, page_w * 0.65])]

# #     elif template == "technical":
# #         tech_name = ParagraphStyle("TechName", fontName="Courier-Bold", fontSize=28, leading=34, textColor=colors.HexColor("#111"), spaceAfter=5)
# #         tech_role = ParagraphStyle("TechRole", fontName="Courier", fontSize=13, leading=16, textColor=colors.HexColor("#666"), spaceAfter=10)
# #         tech_contact = ParagraphStyle("TechContact", fontName="Courier", fontSize=10, leading=14, textColor=colors.HexColor("#888"))
# #         tech_head = ParagraphStyle("TechHead", fontName="Courier-Bold", fontSize=12, leading=16, textColor=colors.HexColor("#111"), spaceBefore=15, spaceAfter=10, backColor=colors.HexColor("#e5e7eb"), borderPadding=4)

# #         body_flow = []
# #         body_flow.extend([Paragraph(_esc(name_txt), tech_name), Paragraph(_esc(role_txt), tech_role), Paragraph(" / ".join([_esc(c) for c in contacts]), tech_contact)])
# #         body_flow.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor("#111"), dash=[5,5], spaceBefore=15, spaceAfter=15))

# #         def tech_section(title, content_flow):
# #             if not content_flow: return []
# #             return [Paragraph(f"// {title}", tech_head)] + content_flow

# #         if data.get("summary"): body_flow.extend(tech_section("PROFILE", [Paragraph(_esc(data["summary"]), body_style)]))
# #         if experience: body_flow.extend(tech_section("EXPERIENCE", [f for x in experience for f in render_entry(x, "experience")]))
        
# #         tags = " &nbsp; ".join([f"<font color='#111'><b>{_esc(_as_text(s))}</b></font>" for s in tech_skills])
# #         if tags: body_flow.extend(tech_section("TECH STACK", [Paragraph(tags, body_style)]))

# #         wrapper = Table([[body_flow]], colWidths=[page_w])
# #         wrapper.setStyle(TableStyle([("BOX", (0,0), (-1,-1), 2, colors.HexColor("#111")), ("LEFTPADDING", (0,0), (-1,-1), 40), ("RIGHTPADDING", (0,0), (-1,-1), 40), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))
# #         story = [Spacer(1, 20), wrapper]

# #     else:
# #         eleg_name = ParagraphStyle("ElegName", fontName="Times-Bold", fontSize=34, leading=40, textColor=colors.HexColor("#111"), alignment=TA_CENTER, spaceAfter=10)
# #         eleg_role = ParagraphStyle("ElegRole", fontName="Times-Roman", fontSize=14, leading=18, textColor=colors.HexColor("#666"), alignment=TA_CENTER, spaceAfter=10)
# #         eleg_contact = ParagraphStyle("ElegContact", fontName="Times-Roman", fontSize=11, leading=15, textColor=colors.HexColor("#888"), alignment=TA_CENTER, spaceAfter=20)
# #         eleg_head = ParagraphStyle("ElegHead", fontName="Times-Bold", fontSize=14, leading=18, textColor=colors.HexColor("#111"), alignment=TA_CENTER, spaceBefore=20, spaceAfter=10)

# #         story.append(Spacer(1, 30))
# #         story.append(Paragraph(_esc(name_txt), eleg_name))
# #         story.append(Paragraph(_esc(role_txt.upper()), eleg_role))
# #         story.append(Paragraph(" · ".join([_esc(c) for c in contacts]), eleg_contact))
# #         story.append(HRFlowable(width="80%", thickness=1, color=colors.HexColor("#111"), spaceAfter=20))

# #         def eleg_section(title, content_flow):
# #             if not content_flow: return []
# #             return [Paragraph(_esc(title.upper()), eleg_head), HRFlowable(width="30%", thickness=1, color=colors.HexColor("#d1d5db"), spaceAfter=10)] + content_flow

# #         if data.get("summary"): story.extend(eleg_section("Profile", [Paragraph(_esc(data["summary"]), ParagraphStyle("ElegP", parent=summary_style, alignment=TA_JUSTIFY))]))
# #         if experience: story.extend(eleg_section("Experience", [f for x in experience for f in render_entry(x, "experience")]))
# #         if education: story.extend(eleg_section("Education", [f for x in education for f in render_entry(x, "education")]))

# #         wrapper = Table([[story]], colWidths=[page_w])
# #         wrapper.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 60), ("RIGHTPADDING", (0,0), (-1,-1), 60), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))
# #         story = [wrapper]

# #     doc.build(story)
# #     return buf.getvalue()

# # def build_letter(content: str) -> bytes:
# #     buf = BytesIO()
# #     doc = SimpleDocTemplate(buf, pagesize=letter, rightMargin=54, leftMargin=54, topMargin=54, bottomMargin=54)
# #     style = ParagraphStyle("Letter", fontName="Helvetica", fontSize=10.5, leading=16, spaceAfter=8)
# #     story = []
# #     for block in (content or "").split("\n\n"):
# #         block = block.strip()
# #         if block:
# #             story.append(Paragraph(_esc(block).replace("\n", "<br/>"), style))
# #             story.append(Spacer(1, 4))
# #     doc.build(story)
# #     return buf.getvalue()

# from io import BytesIO
# from xml.sax.saxutils import escape

# from reportlab.lib.pagesizes import letter
# from reportlab.lib import colors
# from reportlab.lib.styles import ParagraphStyle
# from reportlab.lib.enums import TA_LEFT, TA_RIGHT, TA_CENTER, TA_JUSTIFY
# from reportlab.platypus import (
#     SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
#     HRFlowable, Frame, PageTemplate, BaseDocTemplate
# )

# def _hex(value, fallback="#0f5132"):
#     if isinstance(value, str) and value.startswith("#") and len(value) in (4, 7):
#         try:
#             return colors.HexColor(value)
#         except Exception:
#             pass
#     return colors.HexColor(fallback)

# def _mix(hex1: str, hex2: str, ratio: float = 0.5):
#     try:
#         c1 = colors.HexColor(hex1) if hex1.startswith("#") else colors.HexColor("#" + hex1)
#         c2 = colors.HexColor(hex2) if hex2.startswith("#") else colors.HexColor("#" + hex2)
#         return colors.Color(
#             c1.red * (1 - ratio) + c2.red * ratio,
#             c1.green * (1 - ratio) + c2.green * ratio,
#             c1.blue * (1 - ratio) + c2.blue * ratio,
#         )
#     except Exception:
#         return colors.HexColor("#0f5132")

# def _esc(v):
#     return escape(str(v or ""))

# def _normalize_list(v):
#     if isinstance(v, list):
#         return [item for item in v if item]
#     if isinstance(v, str) and v.strip():
#         return [v.strip()]
#     return []

# def _as_text(v):
#     if isinstance(v, str):
#         return v
#     if isinstance(v, dict):
#         return v.get("name") or v.get("title") or v.get("description") or ""
#     return str(v) if v else ""

# def _initials(name: str) -> str:
#     if not name:
#         return "CV"
#     parts = [p for p in str(name).split() if p]
#     return "".join([p[0] for p in parts[:2]]).upper()

# # ✅ Force to keep everything on ONE PAGE
# class SinglePageDoc(BaseDocTemplate):
#     def __init__(self, filename, **kw):
#         BaseDocTemplate.__init__(self, filename, **kw)
#         frame = Frame(
#             self.leftMargin, self.bottomMargin, self.width, self.height, 
#             id='normal',
#             leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0
#         )
#         template = PageTemplate(id='one_page', frames=[frame])
#         self.addPageTemplates([template])

# def build_resume(data: dict, template: str = "modern", accent: str = "#0f5132") -> bytes:
#     buf = BytesIO()
#     doc = SinglePageDoc(buf, pagesize=letter, rightMargin=-36, leftMargin=-36, topMargin=-36, bottomMargin=-36)

#     page_w, page_h = letter
#     accent_col = _hex(accent)
#     accent_light = _mix(accent, "#ffffff", 0.95)
#     text_dark = colors.HexColor("#111827")
#     text_med = colors.HexColor("#374151")
#     text_muted = colors.HexColor("#6b7280")
#     white = colors.white
#     gold = colors.HexColor("#d4a017")

#     # Styles
#     name_style = ParagraphStyle("Name", fontName="Helvetica-Bold", fontSize=26, leading=32)
#     role_style = ParagraphStyle("Role", fontName="Helvetica-Bold", fontSize=12, leading=16)
#     contact_style = ParagraphStyle("Contact", fontName="Helvetica", fontSize=9, leading=14)
    
#     block_title = ParagraphStyle("BlockTitle", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=accent_col, spaceBefore=10, spaceAfter=4)
#     body_style = ParagraphStyle("Body", fontName="Helvetica", fontSize=10, leading=14, textColor=text_med, spaceAfter=4)
#     entry_title = ParagraphStyle("EntryTitle", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=text_dark, spaceAfter=2)
#     entry_sub = ParagraphStyle("EntrySub", fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=accent_col, spaceAfter=2)
#     entry_date = ParagraphStyle("EntryDate", fontName="Helvetica-Bold", fontSize=9, leading=13, textColor=text_muted, alignment=TA_RIGHT)
#     bullet_style = ParagraphStyle("Bullet", fontName="Helvetica", fontSize=10, leading=14, textColor=text_med, leftIndent=10, spaceAfter=3)
#     summary_style = ParagraphStyle("Summary", fontName="Helvetica", fontSize=10, leading=15, textColor=text_med, alignment=TA_JUSTIFY)

#     def block(title, elements):
#         if not elements:
#             return []
#         return [Paragraph(_esc(title.upper()), block_title), HRFlowable(width="100%", thickness=1.5, color=accent_col, spaceBefore=2, spaceAfter=8)] + elements + [Spacer(1, 10)]

#     def render_entry(item, etype):
#         if not isinstance(item, dict):
#             return []
        
#         title = item.get("job_title") or item.get("degree") or item.get("name") or ""
#         sub = item.get("company") or item.get("institute") or ""
#         dates = " - ".join(filter(None, [item.get("start_date"), item.get("end_date") or item.get("issue_date")]))
        
#         left_cell = []
#         if title: left_cell.append(Paragraph(_esc(title), entry_title))
#         if sub and etype in ("experience", "education"): left_cell.append(Paragraph(_esc(sub), entry_sub))

#         if dates:
#             row = Table([[left_cell, Paragraph(_esc(dates), entry_date)]], colWidths=["75%", "25%"])
#             row.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
#             out = [row]
#         else:
#             out = left_cell

#         if etype == "projects" and item.get("description"):
#             out.append(Paragraph(_esc(item["description"]), body_style))

#         bullets = []
#         for key in ("responsibilities", "achievements"):
#             val = item.get(key)
#             if val:
#                 if isinstance(val, list): bullets.extend(val)
#                 else: bullets.append(val)

#         if bullets:
#             for b in bullets:
#                 out.append(Paragraph(f"<font color='{accent}'>&#8226;</font> {_esc(_as_text(b))}", bullet_style))

#         out.append(Spacer(1, 8))
#         return out

#     personal = data.get("personal", {}) or {}
#     tech_kws = ["html", "css", "js", "javascript", "react", "node", "python", "java", "sql", "git", "office", "excel", "figma", "sketch", "computer", "teaching"]
    
#     tech_skills, soft_skills = [], []
#     for s in _normalize_list(data.get("skills")):
#         if any(k in _as_text(s).lower() for k in tech_kws): tech_skills.append(s)
#         else: soft_skills.append(s)
#     soft_skills.extend(_normalize_list(data.get("achievements")))

#     name_txt = personal.get("full_name") or "Your Name"
#     role_txt = personal.get("professional_title") or ""
#     contacts = [personal.get(k) for k in ["email", "phone", "address", "linkedin", "github", "portfolio"] if personal.get(k)]

#     education = _normalize_list(data.get("education"))
#     experience = _normalize_list(data.get("experience"))
#     projects = _normalize_list(data.get("projects"))

#     story = []

#     # =========================================
#     # 1. MODERN
#     # =========================================
#     if template == "modern":
#         avatar_style = ParagraphStyle("Avatar", fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=white, alignment=TA_CENTER)
#         avatar_cell = Table([[Paragraph(_initials(name_txt), avatar_style)]], colWidths=[64], rowHeights=[64])
#         avatar_cell.setStyle(TableStyle([("BACKGROUND", (0,0),(-1,-1), _mix(accent, "#ffffff", 0.2)), ("VALIGN",(0,0),(-1,-1),"MIDDLE"), ("ALIGN",(0,0),(-1,-1),"CENTER"), ("LEFTPADDING",(0,0),(-1,-1),0), ("RIGHTPADDING",(0,0),(-1,-1),0), ("TOPPADDING",(0,0),(-1,-1),0), ("BOTTOMPADDING",(0,0),(-1,-1),0)]))

#         name_block = [
#             Paragraph(_esc(name_txt), ParagraphStyle("NameMod", parent=name_style, textColor=white, spaceAfter=4)), 
#             Paragraph(_esc(role_txt.upper()), ParagraphStyle("RoleMod", parent=role_style, textColor=gold))
#         ]
#         header_left = Table([[avatar_cell, name_block]], colWidths=[80, None])
#         header_left.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (0,0), 10), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 0)]))

#         contact_block = [Paragraph(_esc(c), ParagraphStyle("C", parent=contact_style, textColor=white, alignment=TA_RIGHT)) for c in contacts]
        
#         header_table = Table([[header_left, contact_block]], colWidths=[page_w * 0.6, page_w * 0.4])
#         header_table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), accent_col), ("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("LEFTPADDING", (0,0), (-1,-1), 30), ("RIGHTPADDING", (0,0), (-1,-1), 30), ("TOPPADDING", (0,0), (-1,-1), 30), ("BOTTOMPADDING", (0,0), (-1,-1), 30)]))

#         left_flow = []
#         edu_elements = []
#         for e in education:
#             if isinstance(e, dict):
#                 if e.get("degree"): edu_elements.append(Paragraph(_esc(e["degree"]), entry_title))
#                 if e.get("institute"): edu_elements.append(Paragraph(_esc(e["institute"]), ParagraphStyle("edusub", fontName="Helvetica", fontSize=9, textColor=text_med, spaceAfter=6)))
#         if edu_elements: left_flow.extend(block("Education", edu_elements))
#         if tech_skills: left_flow.extend(block("Skills", [Paragraph(f"<font color='{accent}'>&#8226;</font> {_esc(_as_text(s))}", bullet_style) for s in tech_skills]))
#         if soft_skills: left_flow.extend(block("Strengths", [Paragraph(f"<font color='{accent}'>&#8226;</font> {_esc(_as_text(s))}", bullet_style) for s in soft_skills]))

#         right_flow = []
#         if data.get("summary"): right_flow.extend(block("Professional Summary", [Paragraph(_esc(data["summary"]), summary_style)]))
#         if experience: right_flow.extend(block("Work Experience", [f for x in experience for f in render_entry(x, "experience")]))
#         if projects: right_flow.extend(block("Projects", [f for x in projects for f in render_entry(x, "projects")]))

#         body_table = Table([[left_flow, right_flow]], colWidths=[page_w * 0.35, page_w * 0.65])
#         body_table.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"), ("BACKGROUND", (0,0), (0,0), accent_light), ("LEFTPADDING", (0,0), (0,0), 30), ("RIGHTPADDING", (0,0), (0,0), 20), ("LEFTPADDING", (1,0), (1,0), 30), ("RIGHTPADDING", (1,0), (1,0), 30), ("TOPPADDING", (0,0), (-1,-1), 30), ("BOTTOMPADDING", (0,0), (-1,-1), 30), ("LINEBEFORE", (1,0), (1,0), 1, colors.HexColor("#e5e7eb"))]))
        
#         story = [header_table, body_table]

#     # =========================================
#     # 2. MINIMAL
#     # =========================================
#     elif template == "minimal":
#         min_name = ParagraphStyle("MinName", fontName="Helvetica", fontSize=32, leading=38, textColor=colors.HexColor("#111"), spaceAfter=10)
#         min_role = ParagraphStyle("MinRole", fontName="Helvetica", fontSize=12, leading=16, textColor=colors.HexColor("#666"), spaceAfter=10)
#         min_contact = ParagraphStyle("MinContact", fontName="Helvetica", fontSize=10, leading=14, textColor=colors.HexColor("#888"))
#         min_head = ParagraphStyle("MinHead", fontName="Helvetica-Bold", fontSize=10, leading=14, textColor=colors.HexColor("#999"), spaceAfter=5)

#         story.append(Spacer(1, 40))
#         story.append(Paragraph(_esc(name_txt), min_name))
#         story.append(Paragraph(_esc(role_txt.upper()), min_role))
#         story.append(Paragraph(" • ".join([_esc(c) for c in contacts]), min_contact))
#         story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#111"), spaceBefore=20, spaceAfter=20))

#         def min_section(title, content_flow):
#             if not content_flow: return []
#             t = Table([[Paragraph(_esc(title.upper()), min_head), content_flow]], colWidths=[120, None])
#             t.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"), ("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 0), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 15)]))
#             return [t]

#         if data.get("summary"): story.extend(min_section("Profile", [Paragraph(_esc(data["summary"]), body_style)]))
#         if experience: story.extend(min_section("Experience", [f for x in experience for f in render_entry(x, "experience")]))
#         if education: story.extend(min_section("Education", [f for x in education for f in render_entry(x, "education")]))
#         if tech_skills: story.extend(min_section("Skills", [Paragraph(_esc(", ".join([_as_text(s) for s in tech_skills])), body_style)]))

#         wrapper = Table([[story]], colWidths=[page_w])
#         wrapper.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 50), ("RIGHTPADDING", (0,0), (-1,-1), 50), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 0)]))
#         story = [wrapper]

#     # =========================================
#     # 3. CORPORATE
#     # =========================================
#     elif template == "corporate":
#         corp_name = ParagraphStyle("CorpName", fontName="Helvetica-Bold", fontSize=34, leading=40, textColor=white, spaceAfter=5)
#         corp_role = ParagraphStyle("CorpRole", fontName="Helvetica", fontSize=16, leading=20, textColor=white, spaceAfter=15)
#         corp_contact = ParagraphStyle("CorpContact", fontName="Helvetica", fontSize=10, leading=14, textColor=colors.HexColor("#e2e8f0"))
        
#         header_block = [Paragraph(_esc(name_txt), corp_name), Paragraph(_esc(role_txt), corp_role), Paragraph(" | ".join([_esc(c) for c in contacts]), corp_contact)]
#         header_table = Table([[header_block]], colWidths=[page_w])
#         header_table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), accent_col), ("LEFTPADDING", (0,0), (-1,-1), 40), ("RIGHTPADDING", (0,0), (-1,-1), 40), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

#         corp_head = ParagraphStyle("CorpHead", fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=accent_col, spaceBefore=15, spaceAfter=10)
#         def corp_section(title, content_flow):
#             if not content_flow: return []
#             return [Paragraph(_esc(title.upper()), corp_head), HRFlowable(width="100%", thickness=2, color=accent_col, spaceAfter=10)] + content_flow

#         body_flow = []
#         if data.get("summary"): body_flow.extend(corp_section("Executive Summary", [Paragraph(_esc(data["summary"]), summary_style)]))
#         if experience: body_flow.extend(corp_section("Professional Experience", [f for x in experience for f in render_entry(x, "experience")]))
#         if education: body_flow.extend(corp_section("Education", [f for x in education for f in render_entry(x, "education")]))
        
#         tags = " &nbsp; ".join([f"<font color='{accent}'><b>{_esc(_as_text(s))}</b></font>" for s in tech_skills])
#         if tags: body_flow.extend(corp_section("Core Competencies", [Paragraph(tags, body_style)]))

#         body_table = Table([[body_flow]], colWidths=[page_w])
#         body_table.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 40), ("RIGHTPADDING", (0,0), (-1,-1), 40), ("TOPPADDING", (0,0), (-1,-1), 20), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

#         story = [header_table, body_table]

#     # =========================================
#     # 4. CREATIVE
#     # =========================================
#     elif template == "creative":
#         side_name = ParagraphStyle("SideName", fontName="Helvetica-Bold", fontSize=24, leading=28, textColor=accent_col, spaceAfter=5)
#         side_role = ParagraphStyle("SideRole", fontName="Helvetica", fontSize=12, leading=16, textColor=text_muted, spaceAfter=30)
#         side_contact = ParagraphStyle("SideContact", fontName="Helvetica", fontSize=10, leading=14, textColor=text_med, spaceAfter=8)
        
#         side_flow = [Paragraph(_esc(name_txt), side_name), Paragraph(_esc(role_txt), side_role)]
#         for c in contacts: side_flow.append(Paragraph(_esc(c), side_contact))
        
#         side_head = ParagraphStyle("SideHead", fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=accent_col, spaceBefore=20, spaceAfter=8)
#         if tech_skills:
#             side_flow.append(Paragraph("SKILLS", side_head))
#             for s in tech_skills: side_flow.append(Paragraph(f"• {_esc(_as_text(s))}", body_style))

#         side_table = Table([[side_flow]], colWidths=[page_w * 0.35])
#         side_table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), _mix(accent, "#ffffff", 0.95)), ("LEFTPADDING", (0,0), (-1,-1), 30), ("RIGHTPADDING", (0,0), (-1,-1), 20), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

#         main_head = ParagraphStyle("MainHead", fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=accent_col, spaceBefore=15, spaceAfter=10)
#         main_flow = []
#         if data.get("summary"): main_flow.extend([Paragraph("ABOUT ME", main_head), Paragraph(_esc(data["summary"]), body_style)])
#         if experience: main_flow.extend([Paragraph("EXPERIENCE", main_head)] + [f for x in experience for f in render_entry(x, "experience")])
#         if projects: main_flow.extend([Paragraph("PROJECTS", main_head)] + [f for x in projects for f in render_entry(x, "projects")])

#         main_table = Table([[main_flow]], colWidths=[page_w * 0.65])
#         main_table.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 30), ("RIGHTPADDING", (0,0), (-1,-1), 30), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

#         story = [Table([[side_table, main_table]], colWidths=[page_w * 0.35, page_w * 0.65])]

#     # =========================================
#     # 5. TECHNICAL
#     # =========================================
#     elif template == "technical":
#         tech_name = ParagraphStyle("TechName", fontName="Courier-Bold", fontSize=28, leading=34, textColor=colors.HexColor("#111"), spaceAfter=5)
#         tech_role = ParagraphStyle("TechRole", fontName="Courier", fontSize=13, leading=16, textColor=colors.HexColor("#666"), spaceAfter=10)
#         tech_contact = ParagraphStyle("TechContact", fontName="Courier", fontSize=10, leading=14, textColor=colors.HexColor("#888"))
#         tech_head = ParagraphStyle("TechHead", fontName="Courier-Bold", fontSize=12, leading=16, textColor=colors.HexColor("#111"), spaceBefore=15, spaceAfter=10, backColor=colors.HexColor("#e5e7eb"), borderPadding=4)

#         body_flow = []
#         body_flow.extend([Paragraph(_esc(name_txt), tech_name), Paragraph(_esc(role_txt), tech_role), Paragraph(" / ".join([_esc(c) for c in contacts]), tech_contact)])
#         body_flow.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor("#111"), dash=[5,5], spaceBefore=15, spaceAfter=15))

#         def tech_section(title, content_flow):
#             if not content_flow: return []
#             return [Paragraph(f"// {title}", tech_head)] + content_flow

#         if data.get("summary"): body_flow.extend(tech_section("PROFILE", [Paragraph(_esc(data["summary"]), body_style)]))
#         if experience: body_flow.extend(tech_section("EXPERIENCE", [f for x in experience for f in render_entry(x, "experience")]))
        
#         tags = " &nbsp; ".join([f"<font color='#111'><b>{_esc(_as_text(s))}</b></font>" for s in tech_skills])
#         if tags: body_flow.extend(tech_section("TECH STACK", [Paragraph(tags, body_style)]))

#         wrapper = Table([[body_flow]], colWidths=[page_w])
#         wrapper.setStyle(TableStyle([("BOX", (0,0), (-1,-1), 2, colors.HexColor("#111")), ("LEFTPADDING", (0,0), (-1,-1), 40), ("RIGHTPADDING", (0,0), (-1,-1), 40), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))
#         story = [Spacer(1, 20), wrapper]

#     # =========================================
#     # 6. ELEGANT
#     # =========================================
#     else:
#         eleg_name = ParagraphStyle("ElegName", fontName="Times-Bold", fontSize=34, leading=40, textColor=colors.HexColor("#111"), alignment=TA_CENTER, spaceAfter=10)
#         eleg_role = ParagraphStyle("ElegRole", fontName="Times-Roman", fontSize=14, leading=18, textColor=colors.HexColor("#666"), alignment=TA_CENTER, spaceAfter=10)
#         eleg_contact = ParagraphStyle("ElegContact", fontName="Times-Roman", fontSize=11, leading=15, textColor=colors.HexColor("#888"), alignment=TA_CENTER, spaceAfter=20)
#         eleg_head = ParagraphStyle("ElegHead", fontName="Times-Bold", fontSize=14, leading=18, textColor=colors.HexColor("#111"), alignment=TA_CENTER, spaceBefore=20, spaceAfter=10)

#         story.append(Spacer(1, 30))
#         story.append(Paragraph(_esc(name_txt), eleg_name))
#         story.append(Paragraph(_esc(role_txt.upper()), eleg_role))
#         story.append(Paragraph(" · ".join([_esc(c) for c in contacts]), eleg_contact))
#         story.append(HRFlowable(width="80%", thickness=1, color=colors.HexColor("#111"), spaceAfter=20))

#         def eleg_section(title, content_flow):
#             if not content_flow: return []
#             return [Paragraph(_esc(title.upper()), eleg_head), HRFlowable(width="30%", thickness=1, color=colors.HexColor("#d1d5db"), spaceAfter=10)] + content_flow

#         if data.get("summary"): story.extend(eleg_section("Profile", [Paragraph(_esc(data["summary"]), ParagraphStyle("ElegP", parent=summary_style, alignment=TA_JUSTIFY))]))
#         if experience: story.extend(eleg_section("Experience", [f for x in experience for f in render_entry(x, "experience")]))
#         if education: story.extend(eleg_section("Education", [f for x in education for f in render_entry(x, "education")]))

#         wrapper = Table([[story]], colWidths=[page_w])
#         wrapper.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 60), ("RIGHTPADDING", (0,0), (-1,-1), 60), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))
#         story = [wrapper]

#     doc.build(story)
#     return buf.getvalue()

# def build_letter(content: str) -> bytes:
#     buf = BytesIO()
#     doc = SimpleDocTemplate(buf, pagesize=letter, rightMargin=54, leftMargin=54, topMargin=54, bottomMargin=54)
#     style = ParagraphStyle("Letter", fontName="Helvetica", fontSize=10.5, leading=16, spaceAfter=8)
#     story = []
#     for block in (content or "").split("\n\n"):
#         block = block.strip()
#         if block:
#             story.append(Paragraph(_esc(block).replace("\n", "<br/>"), style))
#             story.append(Spacer(1, 4))
#     doc.build(story)
#     return buf.getvalue()

from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_RIGHT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, Frame, PageTemplate, BaseDocTemplate, KeepInFrame
)

def _hex(value, fallback="#0f5132"):
    if isinstance(value, str) and value.startswith("#") and len(value) in (4, 7):
        try:
            return colors.HexColor(value)
        except Exception:
            pass
    return colors.HexColor(fallback)

def _mix(hex1: str, hex2: str, ratio: float = 0.5):
    try:
        c1 = colors.HexColor(hex1) if hex1.startswith("#") else colors.HexColor("#" + hex1)
        c2 = colors.HexColor(hex2) if hex2.startswith("#") else colors.HexColor("#" + hex2)
        return colors.Color(
            c1.red * (1 - ratio) + c2.red * ratio,
            c1.green * (1 - ratio) + c2.green * ratio,
            c1.blue * (1 - ratio) + c2.blue * ratio,
        )
    except Exception:
        return colors.HexColor("#0f5132")

def _esc(v):
    return escape(str(v or ""))

def _normalize_list(v):
    if isinstance(v, list):
        return [item for item in v if item]
    if isinstance(v, str) and v.strip():
        return [v.strip()]
    return []

def _as_text(v):
    if isinstance(v, str):
        return v
    if isinstance(v, dict):
        return v.get("name") or v.get("title") or v.get("description") or ""
    return str(v) if v else ""

def _initials(name: str) -> str:
    if not name:
        return "CV"
    parts = [p for p in str(name).split() if p]
    return "".join([p[0] for p in parts[:2]]).upper()

# ✅ Force to keep everything on ONE PAGE (With Shrink Mode)
class SinglePageDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, **kw)
        frame = Frame(
            self.leftMargin, self.bottomMargin, self.width, self.height, 
            id='normal',
            leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0
        )
        template = PageTemplate(id='one_page', frames=[frame])
        self.addPageTemplates([template])

    def build(self, flowables, **kwargs):
        # Wrap flowables in KeepInFrame to shrink content if too large
        frame = Frame(
            self.leftMargin, self.bottomMargin, self.width, self.height, 
            id='normal',
            leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0
        )
        wrapped = KeepInFrame(self.width, self.height, flowables, mode='shrink')
        super().build([wrapped], **kwargs)


def build_resume(data: dict, template: str = "modern", accent: str = "#0f5132") -> bytes:
    buf = BytesIO()
    doc = SinglePageDoc(buf, pagesize=letter, rightMargin=-36, leftMargin=-36, topMargin=-36, bottomMargin=-36)

    page_w, page_h = letter
    accent_col = _hex(accent)
    accent_light = _mix(accent, "#ffffff", 0.95)
    text_dark = colors.HexColor("#111827")
    text_med = colors.HexColor("#374151")
    text_muted = colors.HexColor("#6b7280")
    white = colors.white
    gold = colors.HexColor("#d4a017")

    # Styles
    name_style = ParagraphStyle("Name", fontName="Helvetica-Bold", fontSize=26, leading=32)
    role_style = ParagraphStyle("Role", fontName="Helvetica-Bold", fontSize=12, leading=16)
    contact_style = ParagraphStyle("Contact", fontName="Helvetica", fontSize=9, leading=14)
    
    block_title = ParagraphStyle("BlockTitle", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=accent_col, spaceBefore=10, spaceAfter=4)
    body_style = ParagraphStyle("Body", fontName="Helvetica", fontSize=10, leading=14, textColor=text_med, spaceAfter=4)
    entry_title = ParagraphStyle("EntryTitle", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=text_dark, spaceAfter=2)
    entry_sub = ParagraphStyle("EntrySub", fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=accent_col, spaceAfter=2)
    entry_date = ParagraphStyle("EntryDate", fontName="Helvetica-Bold", fontSize=9, leading=13, textColor=text_muted, alignment=TA_RIGHT)
    bullet_style = ParagraphStyle("Bullet", fontName="Helvetica", fontSize=10, leading=14, textColor=text_med, leftIndent=10, spaceAfter=3)
    summary_style = ParagraphStyle("Summary", fontName="Helvetica", fontSize=10, leading=15, textColor=text_med, alignment=TA_JUSTIFY)

    def block(title, elements):
        if not elements:
            return []
        return [Paragraph(_esc(title.upper()), block_title), HRFlowable(width="100%", thickness=1.5, color=accent_col, spaceBefore=2, spaceAfter=8)] + elements + [Spacer(1, 10)]

    def render_entry(item, etype):
        if not isinstance(item, dict):
            return []
        
        title = item.get("job_title") or item.get("degree") or item.get("name") or ""
        sub = item.get("company") or item.get("institute") or ""
        dates = " - ".join(filter(None, [item.get("start_date"), item.get("end_date") or item.get("issue_date")]))
        
        left_cell = []
        if title: left_cell.append(Paragraph(_esc(title), entry_title))
        if sub and etype in ("experience", "education"): left_cell.append(Paragraph(_esc(sub), entry_sub))

        if dates:
            row = Table([[left_cell, Paragraph(_esc(dates), entry_date)]], colWidths=["75%", "25%"])
            row.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
            out = [row]
        else:
            out = left_cell

        if etype == "projects" and item.get("description"):
            out.append(Paragraph(_esc(item["description"]), body_style))

        bullets = []
        for key in ("responsibilities", "achievements"):
            val = item.get(key)
            if val:
                if isinstance(val, list): bullets.extend(val)
                else: bullets.append(val)

        if bullets:
            for b in bullets:
                out.append(Paragraph(f"<font color='{accent}'>&#8226;</font> {_esc(_as_text(b))}", bullet_style))

        out.append(Spacer(1, 8))
        return out

    personal = data.get("personal", {}) or {}
    tech_kws = ["html", "css", "js", "javascript", "react", "node", "python", "java", "sql", "git", "office", "excel", "figma", "sketch", "computer", "teaching"]
    
    tech_skills, soft_skills = [], []
    for s in _normalize_list(data.get("skills")):
        if any(k in _as_text(s).lower() for k in tech_kws): tech_skills.append(s)
        else: soft_skills.append(s)
    soft_skills.extend(_normalize_list(data.get("achievements")))

    name_txt = personal.get("full_name") or "Your Name"
    role_txt = personal.get("professional_title") or ""
    contacts = [personal.get(k) for k in ["email", "phone", "address", "linkedin", "github", "portfolio"] if personal.get(k)]

    education = _normalize_list(data.get("education"))
    experience = _normalize_list(data.get("experience"))
    projects = _normalize_list(data.get("projects"))

    story = []

    # =========================================
    # 1. MODERN
    # =========================================
    if template == "modern":
        avatar_style = ParagraphStyle("Avatar", fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=white, alignment=TA_CENTER)
        avatar_cell = Table([[Paragraph(_initials(name_txt), avatar_style)]], colWidths=[64], rowHeights=[64])
        avatar_cell.setStyle(TableStyle([("BACKGROUND", (0,0),(-1,-1), _mix(accent, "#ffffff", 0.2)), ("VALIGN",(0,0),(-1,-1),"MIDDLE"), ("ALIGN",(0,0),(-1,-1),"CENTER"), ("LEFTPADDING",(0,0),(-1,-1),0), ("RIGHTPADDING",(0,0),(-1,-1),0), ("TOPPADDING",(0,0),(-1,-1),0), ("BOTTOMPADDING",(0,0),(-1,-1),0)]))

        name_block = [
            Paragraph(_esc(name_txt), ParagraphStyle("NameMod", parent=name_style, textColor=white, spaceAfter=4)), 
            Paragraph(_esc(role_txt.upper()), ParagraphStyle("RoleMod", parent=role_style, textColor=gold))
        ]
        header_left = Table([[avatar_cell, name_block]], colWidths=[80, None])
        header_left.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (0,0), 10), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 0)]))

        contact_block = [Paragraph(_esc(c), ParagraphStyle("C", parent=contact_style, textColor=white, alignment=TA_RIGHT)) for c in contacts]
        
        header_table = Table([[header_left, contact_block]], colWidths=[page_w * 0.6, page_w * 0.4])
        header_table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), accent_col), ("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("LEFTPADDING", (0,0), (-1,-1), 30), ("RIGHTPADDING", (0,0), (-1,-1), 30), ("TOPPADDING", (0,0), (-1,-1), 30), ("BOTTOMPADDING", (0,0), (-1,-1), 30)]))

        left_flow = []
        edu_elements = []
        for e in education:
            if isinstance(e, dict):
                if e.get("degree"): edu_elements.append(Paragraph(_esc(e["degree"]), entry_title))
                if e.get("institute"): edu_elements.append(Paragraph(_esc(e["institute"]), ParagraphStyle("edusub", fontName="Helvetica", fontSize=9, textColor=text_med, spaceAfter=6)))
        if edu_elements: left_flow.extend(block("Education", edu_elements))
        if tech_skills: left_flow.extend(block("Skills", [Paragraph(f"<font color='{accent}'>&#8226;</font> {_esc(_as_text(s))}", bullet_style) for s in tech_skills]))
        if soft_skills: left_flow.extend(block("Strengths", [Paragraph(f"<font color='{accent}'>&#8226;</font> {_esc(_as_text(s))}", bullet_style) for s in soft_skills]))

        right_flow = []
        if data.get("summary"): right_flow.extend(block("Professional Summary", [Paragraph(_esc(data["summary"]), summary_style)]))
        if experience: right_flow.extend(block("Work Experience", [f for x in experience for f in render_entry(x, "experience")]))
        if projects: right_flow.extend(block("Projects", [f for x in projects for f in render_entry(x, "projects")]))

        body_table = Table([[left_flow, right_flow]], colWidths=[page_w * 0.35, page_w * 0.65])
        body_table.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"), ("BACKGROUND", (0,0), (0,0), accent_light), ("LEFTPADDING", (0,0), (0,0), 30), ("RIGHTPADDING", (0,0), (0,0), 20), ("LEFTPADDING", (1,0), (1,0), 30), ("RIGHTPADDING", (1,0), (1,0), 30), ("TOPPADDING", (0,0), (-1,-1), 30), ("BOTTOMPADDING", (0,0), (-1,-1), 30), ("LINEBEFORE", (1,0), (1,0), 1, colors.HexColor("#e5e7eb"))]))
        
        story = [header_table, body_table]

    # =========================================
    # 2. MINIMAL
    # =========================================
    elif template == "minimal":
        min_name = ParagraphStyle("MinName", fontName="Helvetica", fontSize=32, leading=38, textColor=colors.HexColor("#111"), spaceAfter=10)
        min_role = ParagraphStyle("MinRole", fontName="Helvetica", fontSize=12, leading=16, textColor=colors.HexColor("#666"), spaceAfter=10)
        min_contact = ParagraphStyle("MinContact", fontName="Helvetica", fontSize=10, leading=14, textColor=colors.HexColor("#888"))
        min_head = ParagraphStyle("MinHead", fontName="Helvetica-Bold", fontSize=10, leading=14, textColor=colors.HexColor("#999"), spaceAfter=5)

        story.append(Spacer(1, 40))
        story.append(Paragraph(_esc(name_txt), min_name))
        story.append(Paragraph(_esc(role_txt.upper()), min_role))
        story.append(Paragraph(" • ".join([_esc(c) for c in contacts]), min_contact))
        story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#111"), spaceBefore=20, spaceAfter=20))

        def min_section(title, content_flow):
            if not content_flow: return []
            t = Table([[Paragraph(_esc(title.upper()), min_head), content_flow]], colWidths=[120, None])
            t.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"), ("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 0), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 15)]))
            return [t]

        if data.get("summary"): story.extend(min_section("Profile", [Paragraph(_esc(data["summary"]), body_style)]))
        if experience: story.extend(min_section("Experience", [f for x in experience for f in render_entry(x, "experience")]))
        if education: story.extend(min_section("Education", [f for x in education for f in render_entry(x, "education")]))
        if tech_skills: story.extend(min_section("Skills", [Paragraph(_esc(", ".join([_as_text(s) for s in tech_skills])), body_style)]))

        wrapper = Table([[story]], colWidths=[page_w])
        wrapper.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 50), ("RIGHTPADDING", (0,0), (-1,-1), 50), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 0)]))
        story = [wrapper]

    # =========================================
    # 3. CORPORATE
    # =========================================
    elif template == "corporate":
        corp_name = ParagraphStyle("CorpName", fontName="Helvetica-Bold", fontSize=34, leading=40, textColor=white, spaceAfter=5)
        corp_role = ParagraphStyle("CorpRole", fontName="Helvetica", fontSize=16, leading=20, textColor=white, spaceAfter=15)
        corp_contact = ParagraphStyle("CorpContact", fontName="Helvetica", fontSize=10, leading=14, textColor=colors.HexColor("#e2e8f0"))
        
        header_block = [Paragraph(_esc(name_txt), corp_name), Paragraph(_esc(role_txt), corp_role), Paragraph(" | ".join([_esc(c) for c in contacts]), corp_contact)]
        header_table = Table([[header_block]], colWidths=[page_w])
        header_table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), accent_col), ("LEFTPADDING", (0,0), (-1,-1), 40), ("RIGHTPADDING", (0,0), (-1,-1), 40), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

        corp_head = ParagraphStyle("CorpHead", fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=accent_col, spaceBefore=15, spaceAfter=10)
        def corp_section(title, content_flow):
            if not content_flow: return []
            return [Paragraph(_esc(title.upper()), corp_head), HRFlowable(width="100%", thickness=2, color=accent_col, spaceAfter=10)] + content_flow

        body_flow = []
        if data.get("summary"): body_flow.extend(corp_section("Executive Summary", [Paragraph(_esc(data["summary"]), summary_style)]))
        if experience: body_flow.extend(corp_section("Professional Experience", [f for x in experience for f in render_entry(x, "experience")]))
        if education: body_flow.extend(corp_section("Education", [f for x in education for f in render_entry(x, "education")]))
        
        tags = " &nbsp; ".join([f"<font color='{accent}'><b>{_esc(_as_text(s))}</b></font>" for s in tech_skills])
        if tags: body_flow.extend(corp_section("Core Competencies", [Paragraph(tags, body_style)]))

        body_table = Table([[body_flow]], colWidths=[page_w])
        body_table.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 40), ("RIGHTPADDING", (0,0), (-1,-1), 40), ("TOPPADDING", (0,0), (-1,-1), 20), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

        story = [header_table, body_table]

    # =========================================
    # 4. CREATIVE
    # =========================================
    elif template == "creative":
        side_name = ParagraphStyle("SideName", fontName="Helvetica-Bold", fontSize=24, leading=28, textColor=accent_col, spaceAfter=5)
        side_role = ParagraphStyle("SideRole", fontName="Helvetica", fontSize=12, leading=16, textColor=text_muted, spaceAfter=30)
        side_contact = ParagraphStyle("SideContact", fontName="Helvetica", fontSize=10, leading=14, textColor=text_med, spaceAfter=8)
        
        side_flow = [Paragraph(_esc(name_txt), side_name), Paragraph(_esc(role_txt), side_role)]
        for c in contacts: side_flow.append(Paragraph(_esc(c), side_contact))
        
        side_head = ParagraphStyle("SideHead", fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=accent_col, spaceBefore=20, spaceAfter=8)
        if tech_skills:
            side_flow.append(Paragraph("SKILLS", side_head))
            for s in tech_skills: side_flow.append(Paragraph(f"• {_esc(_as_text(s))}", body_style))

        side_table = Table([[side_flow]], colWidths=[page_w * 0.35])
        side_table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), _mix(accent, "#ffffff", 0.95)), ("LEFTPADDING", (0,0), (-1,-1), 30), ("RIGHTPADDING", (0,0), (-1,-1), 20), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

        main_head = ParagraphStyle("MainHead", fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=accent_col, spaceBefore=15, spaceAfter=10)
        main_flow = []
        if data.get("summary"): main_flow.extend([Paragraph("ABOUT ME", main_head), Paragraph(_esc(data["summary"]), body_style)])
        if experience: main_flow.extend([Paragraph("EXPERIENCE", main_head)] + [f for x in experience for f in render_entry(x, "experience")])
        if projects: main_flow.extend([Paragraph("PROJECTS", main_head)] + [f for x in projects for f in render_entry(x, "projects")])

        main_table = Table([[main_flow]], colWidths=[page_w * 0.65])
        main_table.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 30), ("RIGHTPADDING", (0,0), (-1,-1), 30), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))

        story = [Table([[side_table, main_table]], colWidths=[page_w * 0.35, page_w * 0.65])]

    # =========================================
    # 5. TECHNICAL
    # =========================================
    elif template == "technical":
        tech_name = ParagraphStyle("TechName", fontName="Courier-Bold", fontSize=28, leading=34, textColor=colors.HexColor("#111"), spaceAfter=5)
        tech_role = ParagraphStyle("TechRole", fontName="Courier", fontSize=13, leading=16, textColor=colors.HexColor("#666"), spaceAfter=10)
        tech_contact = ParagraphStyle("TechContact", fontName="Courier", fontSize=10, leading=14, textColor=colors.HexColor("#888"))
        tech_head = ParagraphStyle("TechHead", fontName="Courier-Bold", fontSize=12, leading=16, textColor=colors.HexColor("#111"), spaceBefore=15, spaceAfter=10, backColor=colors.HexColor("#e5e7eb"), borderPadding=4)

        body_flow = []
        body_flow.extend([Paragraph(_esc(name_txt), tech_name), Paragraph(_esc(role_txt), tech_role), Paragraph(" / ".join([_esc(c) for c in contacts]), tech_contact)])
        body_flow.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor("#111"), dash=[5,5], spaceBefore=15, spaceAfter=15))

        def tech_section(title, content_flow):
            if not content_flow: return []
            return [Paragraph(f"// {title}", tech_head)] + content_flow

        if data.get("summary"): body_flow.extend(tech_section("PROFILE", [Paragraph(_esc(data["summary"]), body_style)]))
        if experience: body_flow.extend(tech_section("EXPERIENCE", [f for x in experience for f in render_entry(x, "experience")]))
        
        tags = " &nbsp; ".join([f"<font color='#111'><b>{_esc(_as_text(s))}</b></font>" for s in tech_skills])
        if tags: body_flow.extend(tech_section("TECH STACK", [Paragraph(tags, body_style)]))

        wrapper = Table([[body_flow]], colWidths=[page_w])
        wrapper.setStyle(TableStyle([("BOX", (0,0), (-1,-1), 2, colors.HexColor("#111")), ("LEFTPADDING", (0,0), (-1,-1), 40), ("RIGHTPADDING", (0,0), (-1,-1), 40), ("TOPPADDING", (0,0), (-1,-1), 40), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))
        story = [Spacer(1, 20), wrapper]

    # =========================================
    # 6. ELEGANT
    # =========================================
    else:
        eleg_name = ParagraphStyle("ElegName", fontName="Times-Bold", fontSize=34, leading=40, textColor=colors.HexColor("#111"), alignment=TA_CENTER, spaceAfter=10)
        eleg_role = ParagraphStyle("ElegRole", fontName="Times-Roman", fontSize=14, leading=18, textColor=colors.HexColor("#666"), alignment=TA_CENTER, spaceAfter=10)
        eleg_contact = ParagraphStyle("ElegContact", fontName="Times-Roman", fontSize=11, leading=15, textColor=colors.HexColor("#888"), alignment=TA_CENTER, spaceAfter=20)
        eleg_head = ParagraphStyle("ElegHead", fontName="Times-Bold", fontSize=14, leading=18, textColor=colors.HexColor("#111"), alignment=TA_CENTER, spaceBefore=20, spaceAfter=10)

        story.append(Spacer(1, 30))
        story.append(Paragraph(_esc(name_txt), eleg_name))
        story.append(Paragraph(_esc(role_txt.upper()), eleg_role))
        story.append(Paragraph(" · ".join([_esc(c) for c in contacts]), eleg_contact))
        story.append(HRFlowable(width="80%", thickness=1, color=colors.HexColor("#111"), spaceAfter=20))

        def eleg_section(title, content_flow):
            if not content_flow: return []
            return [Paragraph(_esc(title.upper()), eleg_head), HRFlowable(width="30%", thickness=1, color=colors.HexColor("#d1d5db"), spaceAfter=10)] + content_flow

        if data.get("summary"): story.extend(eleg_section("Profile", [Paragraph(_esc(data["summary"]), ParagraphStyle("ElegP", parent=summary_style, alignment=TA_JUSTIFY))]))
        if experience: story.extend(eleg_section("Experience", [f for x in experience for f in render_entry(x, "experience")]))
        if education: story.extend(eleg_section("Education", [f for x in education for f in render_entry(x, "education")]))

        wrapper = Table([[story]], colWidths=[page_w])
        wrapper.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 60), ("RIGHTPADDING", (0,0), (-1,-1), 60), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 40)]))
        story = [wrapper]

    doc.build(story)
    return buf.getvalue()


def build_letter(content: str) -> bytes:
    buf = BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=letter, rightMargin=54, leftMargin=54, topMargin=54, bottomMargin=54)
    style = ParagraphStyle("Letter", fontName="Helvetica", fontSize=10.5, leading=16, spaceAfter=8)
    story = []
    for block in (content or "").split("\n\n"):
        block = block.strip()
        if block:
            story.append(Paragraph(_esc(block).replace("\n", "<br/>"), style))
            story.append(Spacer(1, 4))
    doc.build(story)
    return buf.getvalue()