from app.services.ats_service import analyze

def test_ats_score_range():
    result=analyze('Jordan Doe jordan@example.com Software engineer Skills Python React Experience Developer Education BS Computer Science')
    assert 0 <= result['score'] <= 100
    assert 'section_analysis' in result

def test_job_keyword_matching():
    result=analyze('Python developer with FastAPI experience', 'Python FastAPI MongoDB React')
    assert 'python' in result['matched_keywords']
    assert result['keyword_match'] is not None
