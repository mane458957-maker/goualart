# Lignes du tableau pour la vague Moyen-Orient du 09/12/2026
import json,re,html
S='/tmp/claude-0/-home-claude-goualart/af22b6cb-a4c9-5ebf-9f35-33c5caeb8012/scratchpad/'
P=json.load(open('/home/claude/goualart/piscine/_outils/prospects_2026_12_09.json'))
EM=json.load(open(S+'emirats.json'))['rows']
by={p.get('slug'):p for p in P if p.get('slug')}
def clean(s): return html.unescape(re.sub('<.*?>','',s or '')).strip()
def demo(s): return f"https://studio.goual.fr/piscine/{s}/"
def weak(p): return clean(p.get('weak_point','')).replace('One thing I noticed on your current site: ','')
def hand(p):
    parts=[]
    w=p.get('wa') or p.get('whatsapp')
    if w: parts.append('WhatsApp +'+str(w).lstrip('+'))
    elif p.get('phones'): parts.append('tél. '+p['phones'])
    if p.get('contact_form'): parts.append('formulaire '+p['contact_form'])
    if p.get('instagram'): parts.append(p['instagram'])
    return 'OUI : '+' · '.join(parts)
def sent_row(p):  # E..M
    return [p['email'],'Mail envoyé',None,demo(p['slug']),clean(f"09/12 : mail envoyé (8h Dubaï). Angle : {weak(p)} — {p.get('remark_fr','')}")[:300],(p.get('wa') or p.get('whatsapp') or None),p.get('instagram') or None,None,"'11/12"]
def page_row(p):
    return [p.get('email_other') or None,'Page créée',None,demo(p['slug']),clean("09/12 : démo créée, pas d'email. "+p.get('remark_fr',''))[:300],(p.get('wa') or p.get('whatsapp') or None),p.get('instagram') or None,hand(p),None]
def full(p,kind):
    base=[p.get('company') or p['name'],p.get('city_sheet') or p.get('city'),p.get('site') or None,p.get('phones') or p.get('phone') or None]
    return base+(sent_row(p) if kind=='sent' else page_row(p))
def simple(p,st):
    pre='09/12 : à vérifier à la main. ' if st=='À faire' else '09/12 : Écarté. '
    return [p['name'],p.get('city_sheet') or None,p.get('site') or None,p.get('phones') or p.get('phone') or None,None,st,None,None,clean(pre+(p.get('remark_fr') or ''))[:220],None,None,None,None]
E=[]
def W(sh,cell,rows): E.append({"kind":"writeCells","sheet":sh,"topLeft":cell,"rows":rows})
def note(sh,row,old,add): W(sh,f"I{row}",[[(old or '')+' · '+add]])
# ---------- Émirats
W('Émirats','E169',[sent_row(by['newtech-pools-dubai-uae'])])
W('Émirats','E166',[sent_row(by['sama-al-tawakkal-landscaping-dubai-uae'])])
p=by['eden-gardens-abu-dhabi-uae']; W('Émirats','A176',[full(p,'sent')])
W('Émirats','F170',[['Pas intéressé']]); note('Émirats',170,EM['170'][8],"09/12 : site lu : aucun email ni téléphone (formulaire pop-up), fait partie du groupe Bin Shafar → écarté.")
W('Émirats','F158',[['Pas intéressé']]); note('Émirats',158,EM['158'][8],"09/12 : site lu : info@aqualivin.com vérifié mais site récent et soigné (2025-2026) → écarté (à reprendre si on assouplit).")
note('Émirats',148,EM['148'][8],"09/12 : Royal Olive vérifié → ligne séparée (mail envoyé).")
for r in ['7','43','44','45','46','51','53','55','56','105','107','109','110','111','141','142','149','150','151','152','157']:
    note('Émirats',int(r),EM[r][8],"09/12 : toujours illisible par l'outil.")
names={(EM[k][0] or '').lower() for k in EM}; sites={(EM[k][2] or '').lower() for k in EM}
new=[full(by['royal-olive-landscape-abu-dhabi-uae'],'sent'),full(by['high-design-pools-abu-dhabi-uae'],'page')]
for p in P:
    if p.get('country')!='UAE' or p['verdict'] not in('AFAIRE','ECARTE'): continue
    if p['name'].lower() in names or (p.get('site') and p['site'].lower() in sites): continue
    if any(x in (p.get('site') or '') for x in ['ospools','aqualivin','almasaq','alwasel','lifenity','livingoutdoors','dubaipoolcare','alwahaa','alraheeb','groupamazon','rakpools','umina','abdulsattar','agmpools','alyasaat','alfikree','eggroup','swimco','wmpools','londonpools','intlpools','rwsalain','aquaoxygen','athensprojects']): continue
    new.append(simple(p,'À faire' if p['verdict']=='AFAIRE' else 'Pas intéressé'))
new=[r+[None]*(13-len(r)) for r in new]
new.sort(key=lambda r:{'Mail envoyé':0,'Page créée':1,'À faire':2}.get(r[5],3))
W('Émirats','A190',new)
nUAE=len(new)
# ---------- Qatar
p=by['dolphin-pools-landscaping-doha-qatar']; W('Qatar','A50',[full(p,'page')])
for r in (14,17,21): W('Qatar',f'I{r}',[[None]]) if False else None
# ---------- Bahreïn / KSA / Oman / Koweït : nouvelles lignes actives (insert) + écartés
def by_names(country,verdict,skip):
    return [p for p in P if p.get('country')==country and p['verdict']==verdict and not any(s.lower() in (p['name']+' '+(p.get('site') or '')).lower() for s in skip)]
act={}; ecs={}
act['Bahreïn']=[simple(p,'À faire') for p in by_names('Bahrain','AFAIRE',['Axion','Alfaa','Dolphin','Venicia','Laguna','11 Stars'])]
act['Arabie saoudite']=[full(by['iqbal-almustaqbal-pools-madinah-saudi'],'sent'),full(by['fikra-gardens-pools-dammam-saudi'],'page')]+[simple(p,'À faire') for p in by_names('Saudi','AFAIRE',['citypool','futureswim','almotakhsson','alrayyangroup','greencities','aquatb','elegant','ryadh-home','bostanaljoory'])]
ecs['Arabie saoudite']=[simple(p,'Pas intéressé') for p in by_names('Saudi','ECARTE',['natural-water','bridgeway','masa-constructions','newpool'])]
act['Oman']=[simple(p,'À faire') for p in by_names('Oman','AFAIRE',['misbah','majid','luxuryatlantic'])]
ecs['Oman']=[simple(p,'Pas intéressé') for p in by_names('Oman','ECARTE',['bluestorm','medley','fajr','nawa','ansari','abu rayan'])]
act['Koweït']=[simple(p,'À faire') for p in by_names('Kuwait','AFAIRE',['nasrallah','nasarallah'])]
ecs['Koweït']=[simple(p,'Pas intéressé') for p in by_names('Kuwait','ECARTE',['al-hana','alhanaft','mesk'])]
# mises à jour de lignes existantes (avant insertions)
W('Arabie saoudite','A69',[full(by['tashgeer-landscape-dammam-saudi'],'page')])
W('Arabie saoudite','A88',[full(by['al-rawda-landscape-pools-riyadh-saudi'],'page')])
W('Oman','F21',[['Pas intéressé']]); W('Oman','I21',[["08/12 : nouvelle piste. · 09/12 : Écarté. Boutique en ligne d'équipements, ne construit pas."]])
W('Oman','F22',[['Pas intéressé']]); W('Oman','I22',[["08/12 : nouvelle piste. · 09/12 : Écarté. Fournisseur d'équipements basé à Dubaï."]])
W('Koweït','A12',[full(by['rodain-pools-kuwait'],'sent')])
W('Koweït','F13',[['Pas intéressé']]); W('Koweït','I13',[["08/12 : nouvelle piste. · 09/12 : Écarté. Domaine alhanaft.com détourné (page de jeux d'argent) ; seul contact fixe +965 2246 4414."]])
W('Koweït','I11',[["08/12 : démo créée, pas d'email. Site Wix gratuit ; infos Buildeey (piscines depuis 2013). · 09/12 : toujours aucun email ni WhatsApp trouvé."]])
SEP={'Oman':24,'Arabie saoudite':34,'Bahreïn':14,'Koweït':14}
END={'Oman':57,'Arabie saoudite':107,'Bahreïn':24,'Koweït':31}
for sh in SEP:
    a=act.get(sh,[]); e=ecs.get(sh,[]); n=len(a)
    if n:
        E.append({"kind":"insertRows","sheet":sh,"besideRow":SEP[sh]-1,"side":"below","count":n})
        W(sh,f"A{SEP[sh]}",a)
    if e: W(sh,f"A{END[sh]+n+1}",e)
    print(sh,'actifs',n,'écartés',len(e))
print('Émirats nouvelles lignes',nUAE)
json.dump(E,open(S+'edits.json','w'),ensure_ascii=False)
print(len(E),len(json.dumps(E,ensure_ascii=False)))
