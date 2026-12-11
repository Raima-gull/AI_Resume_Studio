import re
SECTIONS={"contact": ["email","phone"],"summary":["summary","profile","objective"],"experience":["experience","employment","work history"],"education":["education","university","degree"],"skills":["skills","technologies"],"projects":["projects","portfolio"]}
def analyze(text: str, job_description: str=""):
    low=text.lower(); found={k:any(x in low for x in words) for k,words in SECTIONS.items()}
    missing=[k.title() for k,v in found.items() if not v]
    words=set(re.findall(r"[a-zA-Z][a-zA-Z+#.]{2,}",job_description.lower()))
    stop={"the","and","with","for","you","your","our","are","will","this","that","from","have","has","who","what","job","role"}
    keywords=sorted(words-stop)
    matched=[x for x in keywords if x in low]
    keyword_score=round(100*len(matched)/max(1,len(keywords))) if keywords else None
    section_score=round(100*sum(found.values())/len(found))
    readability=min(100,max(20,100-(len(text.split())//45)*3))
    score=round(section_score*.55+readability*.2+(keyword_score if keyword_score is not None else 65)*.25)
    rec=[]
    if missing: rec.append("Consider adding these sections if relevant: "+", ".join(missing))
    if keyword_score is not None and keyword_score<60: rec.append("Add relevant skills and terminology from the job description where they accurately reflect your experience.")
    if len(text.split())<150: rec.append("Your resume is quite brief; add specific responsibilities, projects, and measurable outcomes where truthful.")
    if not rec: rec.append("Keep formatting consistent and tailor relevant experience to each role.")
    return {"score":score,"score_label":"Estimated compatibility score — not a guarantee of passing an employer's ATS","section_analysis":found,"missing_sections":missing,"keyword_match":keyword_score,"matched_keywords":matched[:40],"missing_keywords":[x for x in keywords if x not in low][:40],"strengths":[k.title()+" section detected" for k,v in found.items() if v],"weaknesses":missing,"recommendations":rec,"readability_score":readability}
