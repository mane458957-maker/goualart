# Lignes du tableau pour la vague Moyen-Orient du 08/12/2026
import json,re,html
P=json.load(open('/home/claude/goualart/piscine/_outils/prospects_2026_12_08.json'))
SHEET={'UAE':'Émirats','Qatar':'Qatar','Oman':'Oman','Saudi':'Arabie saoudite','Bahrain':'Bahreïn','Kuwait':'Koweït'}
def clean(s): return html.unescape(re.sub('<.*?>','',s or '')).strip() or None
def hand(p):
    parts=[]
    if p.get('wa'): parts.append('WhatsApp +'+p['wa'])
    elif p.get('phones'): parts.append('tél. '+p['phones'])
    if p.get('contact_form'): parts.append('formulaire '+p['contact_form'])
    if p.get('instagram'): parts.append(p['instagram'])
    return 'OUI : '+' · '.join(parts)
act={};ecs={};seen=set()
for p in P:
    v=p.get('verdict'); c=p.get('country') or 'UAE'
    if p['name'] in seen: continue
    seen.add(p['name'])
    if p.get('_src','').endswith('p_oman.json') and 'SSG' in p['name']: continue
    sh=SHEET[c]
    weak=(p.get('weak_point') or '').replace('One thing I noticed on your current site: ','')
    demo=f"https://studio.goual.fr/piscine/{p['slug']}/" if v in('OK','PAGE') else None
    if v=='OK':
        row=[p['company'],p['city_sheet'],p['site'],p['phones'] or None,p['email'],'Mail envoyé',None,demo,clean(f"08/12 : mail envoyé (8h Dubaï). Angle : {weak} — {p.get('remark_fr','').replace('HORS ZONE (Dubaï, trouvé en cherchant la KSA) — à ajouter à l\'onglet Émirats. ','')}")[:260],p.get('wa') or p.get('whatsapp') or None,p.get('instagram') or None,None,"'10/12"]
        act.setdefault(sh,[]).append(row)
    elif v=='PAGE':
        row=[p['company'],p['city_sheet'],p.get('site') or None,p['phones'] or None,(p.get('email_other') or None),'Page créée',None,demo,clean("08/12 : démo créée, pas d'email. "+p.get('remark_fr',''))[:260],p.get('wa') or p.get('whatsapp') or None,p.get('instagram') or None,hand(p),None]
        act.setdefault(sh,[]).append(row)
    else:
        unver=any(x in (p.get('site') or '') for x in ['arabianpoolsqatar','newtechpools','ospools','egls.ae','samaaltawakkal'])
        st='À faire' if (v=='AFAIRE' or unver) else 'Pas intéressé'
        pre="08/12 : site non consultable par l'outil → à vérifier à la main. " if st=='À faire' else '08/12 : Écarté. '
        row=[p['name'],p.get('city_sheet') or None,p.get('site') or None,p.get('phones') or None,None,st,None,None,clean(pre+(p.get('remark_fr') or ''))[:170],p.get('wa') or None,p.get('instagram') or None,None,None]
        (act if st=='À faire' else ecs).setdefault(sh,[]).append(row)
X=[('Koweït',['Rodain Pools & SPA','Kuwait','rodainpools.com','+965 2241 6324']),('Koweït',['AL-HANA UNITED (fontaines & piscines)','Kuwait','alhanaft.com','+965 2246 4414']),
   ('Bahreïn',['Axion Imagineering (paysagisme, piscines, intérieurs)','Bahrain','axionimagineering.com','+973 1700 5795']),
   ('Arabie saoudite',['City Pool',None,'citypool.net',None]),('Arabie saoudite',['Future Swim',None,'futureswim.sa',None]),('Arabie saoudite',['Al Motakhsson',None,'almotakhsson.sa',None]),('Arabie saoudite',['Al Rayyan Group',None,'alrayyangroup.org',None]),('Arabie saoudite',['Al Madaen Al Khadra (مؤسسة المدائن الخضراء)','Jeddah','greencities-sa.com',None]),
   ('Oman',['Blue Storm International',None,'bluestorminternational.com',None]),('Oman',['Medley Pool',None,'medleypool.com',None]),('Oman',['Misbah Al Noor',None,'misbahalnoor.com',None])]
for sh,b in X:
    act.setdefault(sh,[]).append(b+[None,'À faire',None,None,"08/12 : nouvelle piste, site non consultable par l'outil → à vérifier à la main.",None,None,None,None])
SEP={'Qatar':21,'Oman':20,'Arabie saoudite':28,'Bahreïn':13,'Koweït':10}
END={'Émirats':162,'Qatar':57,'Oman':42,'Arabie saoudite':91,'Bahreïn':21,'Koweït':22}
edits=[{"kind":"writeCells","sheet":"Arabie saoudite","topLeft":"F22","rows":[["Rebond"]]},
       {"kind":"writeCells","sheet":"Arabie saoudite","topLeft":"L22","rows":[["OUI (rebond) : WhatsApp +966 53 918 5576 (seul autre contact connu)",None]]}]
for sh in END:
    a=act.get(sh,[]); e=ecs.get(sh,[])
    if sh=='Émirats':
        rows=[r+[None] for r in a+e]
        if rows: edits.append({"kind":"writeCells","sheet":sh,"topLeft":f"A{END[sh]+1}","rows":rows})
        continue
    n=len(a)
    if n:
        edits.append({"kind":"insertRows","sheet":sh,"besideRow":SEP[sh]-1,"side":"below","count":n})
        edits.append({"kind":"writeCells","sheet":sh,"topLeft":f"A{SEP[sh]}","rows":a})
    if e: edits.append({"kind":"writeCells","sheet":sh,"topLeft":f"A{END[sh]+n+1}","rows":e})
for sh in END: print(sh,len(act.get(sh,[])),len(ecs.get(sh,[])))
json.dump(edits,open('/tmp/claude-0/-home-claude-goualart/52317dc2-e51f-57bf-b02e-97f79f6f4977/scratchpad/edits.json','w'),ensure_ascii=False)
print(len(json.dumps(edits,ensure_ascii=False)))
