"""Core: rank space careers against a skills profile. Pure, deterministic."""
CAREERS=[
 ("Astrophysics",{"math":5,"physics":5,"coding":4,"research":5,"communication":2}),
 ("Aerospace Engineering",{"math":5,"physics":4,"coding":3,"engineering":5,"teamwork":3}),
 ("Mission Operations",{"physics":3,"coding":3,"engineering":3,"teamwork":5,"communication":4}),
 ("Space Data Science",{"math":5,"coding":5,"research":3,"communication":3}),
 ("Astrobiology",{"physics":2,"coding":2,"research":5,"biology":5,"communication":3}),
 ("Satellite Systems",{"math":4,"physics":4,"coding":4,"engineering":5}),
 ("Science Communication",{"research":3,"communication":5,"teamwork":3,"coding":1}),
 ("Space Policy & Law",{"research":4,"communication":5,"teamwork":4}),
]
SKILLS=["math","physics","coding","engineering","research","biology","communication","teamwork"]
def analyze(profile):
    if not isinstance(profile,dict): raise ValueError("profile must be an object")
    skills=profile.get("skills",{})
    if not isinstance(skills,dict): raise ValueError("skills must be an object")
    clean={}
    for s in SKILLS:
        v=skills.get(s,0)
        if not isinstance(v,(int,float)) or isinstance(v,bool) or not 0<=v<=5:
            raise ValueError(f"skill {s} must be a number 0..5")
        clean[s]=float(v)
    ranked=[]
    for name,needs in CAREERS:
        total=sum(needs.values()); got=sum(min(clean[s],need) for s,need in needs.items())
        score=round(100*got/total) if total else 0
        gaps=sorted(({"skill":s,"have":clean[s],"need":need,"gap":need-clean[s]} for s,need in needs.items() if clean[s]<need),
                    key=lambda g:(-g["gap"],g["skill"]))
        ranked.append({"career":name,"score":score,"gaps":gaps})
    ranked.sort(key=lambda r:(-r["score"],r["career"]))
    best=ranked[0]
    plan=[f"Raise {g['skill']} from {g['have']:g} to {g['need']:g} (course, project or mentor practice)" for g in best["gaps"][:3]]
    if not plan: plan=["Build a portfolio project and apply for internships or research placements"]
    return {"headline":f"{best['career']} · {best['score']}/100","score":best["score"],"best":best["career"],
            "ranking":ranked,"study_plan":plan,"skills":clean,
            "note":"Planning aid only — check real course and job requirements with institutions and employers."}
DEMO_PROFILE={"name":"Demo student","skills":{"math":5,"physics":4,"coding":3,"engineering":5,"research":2,"biology":1,"communication":3,"teamwork":4}}
def demo(): return analyze(DEMO_PROFILE)
def grafico_svg():
    d=demo(); rows=[]
    for i,r in enumerate(d["ranking"]):
        y=70+i*52; w=int(r["score"]*5.2)
        rows.append(f'<text x="30" y="{y+18}" fill="#eef4ff" font-family="sans-serif" font-size="17">{r["career"]}</text>'
                    f'<rect x="300" y="{y}" width="{w}" height="26" rx="13" fill="#7dd3fc"/>'
                    f'<text x="{312+w}" y="{y+19}" fill="#7dd3fc" font-family="sans-serif" font-size="16">{r["score"]}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 520"><rect width="900" height="520" rx="28" fill="#0a1022"/>'
            '<text x="30" y="42" fill="#fff" font-family="sans-serif" font-size="26" font-weight="700">Space Careers Compass — demo fit scores</text>'
            + "".join(rows) + "</svg>\n")
