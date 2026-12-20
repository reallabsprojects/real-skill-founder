"""Deterministic, explainable project-gap and candidate-ranking engine.
No external model, telemetry, source upload or code execution.
"""
import re
import unicodedata

# Curated generic queries; never send raw project descriptions to GitHub.
PROFILES = {
    'frontend': (['react','vue','angular','frontend','nextjs','رابط کاربری','فرانت'], ['frontend development','accessibility','frontend testing']),
    'backend': (['backend','api','fastapi','django','nodejs','بک اند','بک‌اند','رابط برنامه نویسی'], ['api design','backend testing','database migrations']),
    'design': (['figma','ui','ux','design','branding','طراحی','لوگو','هویت بصری'], ['design system','accessibility','brand identity']),
    'media': (['video','motion','animation','reels','youtube','موشن','ویدیو','انیمیشن','ریلز'], ['video editing','motion graphics','content production']),
    'data': (['sql','analytics','data','pandas','spreadsheet','داده','اکسل','تحلیل داده'], ['data analysis','sql optimization','data validation']),
    'mobile': (['android','ios','flutter','react native','apk','موبایل','اندروید'], ['mobile development','mobile testing','accessibility']),
    'security': (['security','auth','authentication','privacy','حریم خصوصی','حفاظت از داده\u200cها','امنیت','احراز هویت'], ['security review','dependency audit']),
    'documentation': (['docs','documentation','readme','release','github','مستندات','انتشار','گیت‌هاب'], ['technical documentation','release engineering']),
    'automation': (['automation','workflow','agent','mcp','skill','اسکیل','اتوماسیون','دستیار'], ['agent workflow','skill development','integration testing']),
}

def normalize(text):
    text=unicodedata.normalize('NFKC',text).casefold().replace('ي','ی').replace('ك','ک')
    # Ignore Arabic vowel marks and elongation without dropping marks in other scripts.
    text = ''.join(
        ch for ch in text
        if ch != '\u0640' and not (
            unicodedata.category(ch) == 'Mn' and unicodedata.name(ch, '').startswith('ARABIC ')
        )
    )
    return ' '.join(re.sub(r'[^\w]+',' ',text.replace('_',' ')).split())

def words(text): return set(normalize(text).split())

def contains(text, phrase): return ' '+normalize(phrase)+' ' in ' '+normalize(text)+' '

def plan(task, installed=()):
    hits=[]; capabilities={}
    for domain,(aliases,queries) in PROFILES.items():
        matched=[x for x in aliases if contains(task,x)]
        if matched:
            hits.append({'domain':domain,'matched':matched})
            for query in queries: capabilities.setdefault(query,[]).append(domain)
    results=[]
    for query,domains in capabilities.items():
        # A match is only a possible overlap, not confirmed coverage.
        options=[x['name'] for x in installed if words(query) <= words(x['name']+' '+x['description'])]
        results.append({'capability':query,'domains':domains,'status':'possible-existing-coverage' if options else 'candidate-gap','existing_matches':options,'search_query':query})
    return {'method':'local keyword rules; not an LLM','domains':hits,'capabilities':results,'needs_manual_analysis':not hits,'search_privacy':'Only curated generic search terms are emitted; review before network use.'}

def rank(query,candidates):
    terms=words(query)
    results=[]
    for c in candidates:
        name=words(c['name']); desc=words(c['description']); matches=terms & (name|desc)
        score=round(80*len(matches)/max(1,len(terms))+20*len(terms&name)/max(1,len(terms)))
        results.append({**c,'relevance_score':score,'matched_terms':sorted(matches),'status':'unreviewed; relevance only'})
    return sorted(results,key=lambda c:(-c['relevance_score'],c['repository'],c['path']))
