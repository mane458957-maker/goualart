import sys, json; sys.path.insert(0, '/home/claude/goualart/piscine/_outils')
from mail_templates import signature_html, signature_text
OUT = '/tmp/claude-0/-home-claude-goualart/b52923af-2d27-5100-aef8-75ed5dd3ef54/scratchpad/mails.json'
RAW = 'https://raw.githubusercontent.com/mane458957-maker/goualart/main/'
M = [
 ('fr', 'reves-d-o', "Rêves d'Ô", 'contact@revesdo.fr', 'Bonjour,',
  "Sur votre site actuel, la page « Nos réalisations » ne présente qu'un seul chantier et le compteur « Années d'Expérience » de l'accueil s'affiche sans chiffre : avec 101 avis Google à 5/5, vos réalisations méritent d'être mises en avant."),
 ('fr', 'mgw-piscines', 'MGW Piscines', 'contact@mgwpiscines.fr', 'Bonjour,',
  "Sur votre site actuel, le pied de page affiche toujours « © 2019 », et l'accueil annonce à la fois « 18 ans d'expérience » et « plus de +15 ans » : la démo présente votre savoir-faire de façon plus nette."),
 ('fr', 'o3-piscine', 'O3 Piscine', 'O3piscine@orange.fr', 'Bonjour,',
  "Sur votre site actuel, plusieurs descriptions de services s'arrêtent au milieu de la phrase (par exemple « …remplacement du liner par ») et le formulaire de contact affiche « Addresse » : de petits détails que vos visiteurs remarquent."),
 ('fr', 'mes-piscines-blaye', 'Mes Piscines Blaye', 'mespiscinesblaye@gmail.com', 'Bonjour,',
  "Sur votre site actuel, la section « Nos points forts » de l'accueil n'affiche que trois titres sans texte, et on lit « Entretien Professionnel de Piscine à Blay » au lieu de Blaye."),
 ('fr', 'svb-piscines', 'SVB Piscines', 'contact@svb-piscines.com', 'Bonjour,',
  "Sur votre site actuel, le lien du pied de page vers les mini piscines est écrit « mini psicine », et les liens de la rubrique « Les 8 étapes » renvoient tous vers la page d'accueil."),
 ('fr', 'blootiful', 'Blootiful', 'hello@blootiful.com', 'Bonjour,',
  "Sur blootiful.com, la page d'accueil affiche encore les textes par défaut du thème (« No menu assigned » et quatre blocs « Widget Area… ») et aucune photo de vos réalisations : la démo donne tout de suite envie de vous contacter."),
 ('us', 'able-pools-and-spas', 'Able Pools and Spas', 'info@ablepoolsandspas.com', 'Hi Sam and Caroline,',
  "One thing I noticed on your current site: the homepage banner still shows generic template copy (\"We Are Professional Marketer Experts · 10+ Years Experience\"), which undersells a company with roots going back to 1995, and several menu items lead nowhere."),
 ('us', 'merodynamic-pools', 'Merodynamic Pools', 'info@merodynamicpools.com', 'Hi there,',
  "One thing I noticed on your current site: the homepage counters show \"Years Experience 0 +\" and \"happy Clients 0 +\", and the footer copyright reads 2005-2027. With 114 Google reviews at 4.9, your real numbers deserve to show."),
 ('us', 'fox-bros-pools', "Fox Bro's Pools", 'sales@foxbrospools.com', 'Hi Dave,',
  "One thing I noticed on your current site: the homepage step heading reads \"PROJECT PLANING\", and the footer has a doubled © (\"© Copyright 2026 © ... All Right Reserved\"). Small details, but a 5.0 rating deserves a flawless site."),
 ('us', 'coastal-custom-pool-spa', 'Coastal Custom Pool & Spa', 'info@coastalcustompoolandspa.com', 'Hi there,',
  "One thing I noticed on your current site: it gives three different founding dates (\"since 1993\" in the Google description, \"since 1994\" in the footer and \"over 30 years\" in the text)."),
 ('us', 'supreme-pools-spas', 'Supreme Pools & Spas', 'info@supremepoolsandspas.net', 'Hi there,',
  "One thing I noticed on your current site: the homepage \"Send Us a Message\" form only shows \"Notice: JavaScript is required for this content.\", and the social icons in the header link to \"#\", so some visitors can't reach you from the homepage."),
 ('us', 'petri-pools', 'Petri Pools', 'petripools@gmail.com', 'Hi Justin,',
  "One thing I noticed on your current site: the footer is still frozen at \"Copyright © 2019\", and the BBB badge reads \"Check out out BBB rating!\". With 185 Google reviews at 4.8, your work deserves a site that looks just as current."),
]
B = 'font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.6;color:#0b1620'
out = []
for lang, slug, co, to, hi, weak in M:
    url = f'https://studio.goual.fr/piscine/{slug}/'
    if lang == 'fr':
        subj = f'{co} : une vitrine premium pour vos piscines'
        p1 = f"Je me suis permis de refaire votre site, pour vous montrer ce que {co} pourrait présenter à ses clients :"
        feats = ["le client choisit son carrelage et son modèle de piscine", "il passe du jour à la nuit et allume les projecteurs", "il voit le résultat directement dans une villa"]
        btn = f'Voir la démo {co}'
        offer = "<b>Offre du moment : 500 € TTC</b>, retouches selon vos préférences incluses, connexion de votre nom de domaine et de votre mail ; options à discuter."
        offer_t = "Offre du moment : 500 € TTC, retouches selon vos préférences incluses, connexion de votre nom de domaine et de votre mail ; options à discuter."
        end = "Je reste disponible pour en parler par téléphone ou WhatsApp.<br><br>Bien cordialement,<br>L'équipe Goual Studio"
        end_t = "Je reste disponible pour en parler par téléphone ou WhatsApp.\n\nBien cordialement,\nL'équipe Goual Studio"
        sig, sigt = signature_html('fr'), signature_text('fr')
    else:
        subj = f'{co}: your new website is ready'
        p1 = f"I took the liberty of redesigning your website, to show what {co} could offer its clients:"
        feats = ["homeowners pick their pool model and tile finish", "they switch from day to night and turn on the pool lights", "they see the result right away in a real backyard setting"]
        btn = f'Open the {co} demo'
        offer = "<b>Current offer: $500, all included</b> (domain connection, professional email, small adjustments)."
        offer_t = "Current offer: $500, all included (domain connection, professional email, small adjustments)."
        end = "Happy to walk you through it on a quick call.<br><br>Best regards,<br>The Goual Studio team"
        end_t = "Happy to walk you through it on a quick call.\n\nBest regards,\nThe Goual Studio team"
        sig, sigt = signature_html('us'), signature_text('us')
    li = ''.join(f'<li>{f}</li>' for f in feats)
    html = (f'<div style="{B};max-width:620px">'
            f'<p>{hi}</p><p>{p1}</p><ul style="padding-left:20px;margin:0 0 14px">{li}</ul>'
            f'<p style="margin:18px 0"><a href="{url}"><img src="cid:apercu" alt="{btn}" width="560" style="width:100%;max-width:560px;border-radius:12px;border:1px solid #e3e8ee;display:block"></a></p>'
            f'<p style="margin:18px 0"><a href="{url}" style="background:#2bb3c0;color:#fff;text-decoration:none;padding:12px 22px;border-radius:999px;font-weight:bold;display:inline-block">{btn}</a></p>'
            f'<p>{weak}</p><p>{offer}</p><p>{end}</p>{sig}</div>')
    text = f"{hi}\n\n{p1}\n" + ''.join(f"- {f}\n" for f in feats) + f"\n{btn}{' :' if lang == 'fr' else ':'} {url}\n\n{weak}\n\n{offer_t}\n\n{end_t}\n\n{sigt}\n"
    out.append(dict(slug=slug, to=to, subject=subj, html=html, text=text,
                    attachments=[{"filename": "apercu.jpg", "url": RAW + f"piscine/{slug}/apercu.jpg", "contentId": "apercu"},
                                 {"filename": "goual-studio-logo.png", "url": RAW + "img/goual-studio-logo.png", "contentId": "logo"}]))
json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=0)
print(len(out))
