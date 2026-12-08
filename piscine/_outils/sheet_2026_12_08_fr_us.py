# Lignes du tableau pour la vague FR/US du 08/12/2026
import json
S='/tmp/claude-0/-home-claude-goualart/d3990792-6973-579e-984a-e3d201fdf04a/scratchpad'
A=json.load(open('/home/claude/goualart/piscine/_outils/prospects_2026_12_08_fr_us.json'))
US_OLD=json.load(open(S+'/us.json'))['rows']
RECHECK={'Berry Family Pools','Affordable Pools Inc','Sparkling Kleen Pools & Spas','Pelican Pools','Raszl Inc. Custom Pools and Spas','Waterline Piscine','Rv Piscines','MR Piscines','Piscine 38'}
FR_EXIST={'Rouergue Piscines':294,'Duetto Piscine':295,'Corse Piscine Services':296,'Gillouin Piscine':297,'Piscines Béoustès':300,'K Loisir Piscines':301,'Vert et Bleu Piscine et Paysage':302}
US_EXIST={'Georgia Gunite & Pool Company':7,'Waterside Pools and Spas':248,'CCH Pools':251,'Berry Family Pools':252,'Sequoyah Pools':253,'Good Vibes Pool Company':254,"Arnold's Pools":255}
def demo(p): return f"https://studio.goual.fr/piscine/{p['slug']}/"
def hand(p):
    parts=[]
    if p.get('contact_form'): parts.append('formulaire '+p['contact_form'])
    if p.get('phone'): parts.append('tél. '+p['phone'])
    if p.get('mobile'): parts.append('portable '+p['mobile'])
    if p.get('instagram'): parts.append(p['instagram'])
    if p.get('email_other'): parts.append('email annuaire NON vérifié : '+p['email_other'].split(' ')[0])
    return 'OUI : '+' · '.join(parts)
def status(p):
    v=p['verdict']
    if v=='OK': return 'Mail envoyé'
    if v=='PAGE': return 'Page créée'
    if v=='A_VERIFIER' or p['name'] in RECHECK: return 'À faire'
    return 'Pas intéressé'
def rem(p):
    v=p['verdict']; r=(p.get('remark_fr') or '').strip()
    if not r.startswith('08/12'):
        pre={'OK':'08/12 : mail envoyé (20h Dubaï). ','PAGE':"08/12 : démo créée, pas d'email vérifié sur le site. "}.get(v, '08/12 : à revérifier (avis/site non confirmés). ' if status(p)=='À faire' else '08/12 : écarté — ')
        r=pre+r
    if v in('OK','PAGE') and p.get('weak'): r+=' Angle : '+p['weak'].replace('Petite remarque sur votre site actuel : ','').replace('One thing I noticed on your current site: ','')
    return r[:450]
fr_up=[];fr_new=[];us_up=[];us_new=[]
for p in A:
    us=p['_src'].startswith('p_us'); st=status(p); v=p['verdict']
    d=demo(p) if v in('OK','PAGE') else None
    L=hand(p) if v=='PAGE' else None
    M="'10/12" if v=='OK' else None
    if not us:
        row=[p['name'],p.get('city_sheet'),p.get('reviews') if isinstance(p.get('reviews'),int) else None,p.get('rating'),p.get('phone') or None,st,p.get('contact_name') or (p.get('email') or None),d,rem(p),p.get('whatsapp') or None,p.get('instagram') or None,L,M]
        if p['name'] in FR_EXIST: fr_up.append((FR_EXIST[p['name']],row))
        else: fr_new.append(row)
    else:
        row=[p['name'],p.get('city_sheet'),p.get('site') or None,p.get('phone') or None,p.get('email') or None,st,p.get('contact_name') or None,d,rem(p),p.get('whatsapp') or None,p.get('instagram') or None,L,M]
        if p['name'] in US_EXIST:
            n=US_EXIST[p['name']]; old=US_OLD[str(n)]
            row=[old[i] if row[i] is None and i not in (7,11,12) else row[i] for i in range(13)]
            row[8]=(rem(p)+' | Avant : '+(old[8] or ''))[:500]
            us_up.append((n,row))
        else: us_new.append(row)
X='08/12 : nouvelle piste signalée, non vérifiée (budget de recherche épuisé) → à vérifier.'
fr_new+=[['Dr Piscine','Biguglia (2B)',52,5.0,None,'À faire',None,None,X+' 52 avis web 5,0, société créée le 15/04/2026 (< 1 an). Site drpiscine.fr non consulté.',None,None,None,None],
 ['Combe Piscine','Romans-sur-Isère (26)',118,4.5,None,'À faire',None,None,X+' 118 avis web 4,5 (lespiscinistes).',None,None,None,None],
 ['Le Pisciniste','Albias (82)',94,None,None,'À faire',None,None,X+' 94 avis (my-piscine.fr, liste Albias), site introuvable.',None,None,None,None],
 ['Aquasub82','Albias (82)',78,None,None,'À faire',None,None,X+' 78 avis (my-piscine.fr, liste Albias), site introuvable.',None,None,None,None]]
us_new+=[['Barrett Pools','Corpus Christi, TX','barrettpools.com',None,None,'À faire',None,None,X+' 42 ans d\'activité ; site non consultable.',None,None,None,None],
 ['Galloway Pools & Spas','Corpus Christi, TX','gallowaypools.com','361-855-5557',None,'À faire',None,None,X+' Membre Master Pools Guild ; site non vérifié.',None,None,None,None]]
edits=[]
for n,r in fr_up: edits.append({"kind":"writeCells","sheet":"France","topLeft":f"A{n}","rows":[r]})
for n,r in us_up: edits.append({"kind":"writeCells","sheet":"USA","topLeft":f"A{n}","rows":[r]})
edits.append({"kind":"writeCells","sheet":"France","topLeft":"A346","rows":fr_new})
edits.append({"kind":"writeCells","sheet":"USA","topLeft":"A316","rows":us_new})
json.dump(edits,open(S+'/edits_frus.json','w'),ensure_ascii=False)
print(len(fr_up),len(fr_new),len(us_up),len(us_new))
for r in fr_new+us_new:
    if r[5]!='Pas intéressé': print(r[0],r[5],r[7],r[11],r[12])
