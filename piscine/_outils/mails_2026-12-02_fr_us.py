import sys, json; sys.path.insert(0, '/home/claude/goualart/piscine/_outils')
from mail_templates import signature_html, signature_text
OUT = '/tmp/claude-0/-home-claude-goualart/d3518016-7479-5225-87a0-92251f79fb8f/scratchpad/mails.json'
RAW = 'https://raw.githubusercontent.com/mane458957-maker/goualart/main/'
M = [
 ('us', 'thompson-pools', 'Thompson Pools', 'info@thompsonpoolsinc.com', 'Hi there,',
  "One thing I noticed on your current site: the home page button 'New Pool Construction & Remodels' leads to the Maintenance page, and the Custom Concrete Pools page has no photos or description yet. Your decades of pool building deserve to be front and center."),
 ('us', 'mandalay-pools-and-spas', 'Mandalay Pools & Spas', 'dukemendel@verizon.net', 'Hi there,',
  "One thing I noticed on your current site: it is a single page with no menu, and the 'Explore', 'Learn More' and 'Get Started' buttons all just open an email instead of showing your services or a quote form."),
 ('us', 'pamlico-pool-company', 'Pamlico Pool Company', 'office@pamlicopools.com', 'Hi there,',
  "One thing I noticed on your current site: the 'Areas We Serve' menu item is a dead link, and its dropdown labels the Greensboro page 'Swimming Pool Builder Greensboro GA' while the others are plain town names."),
 ('us', 'azure-pools', 'Azure Pools & Spas', 'info@azurepoolsonline.com', 'Hi Steve,',
  "One thing I noticed on your current site: the page title spells the town 'Sandford, NC', and the About page has a few typos ('Thank your for visiting', 'click one the contact buttons')."),
 ('us', 'central-florida-swimming-pools', 'Central Florida Swimming Pools', 'cfspools@yahoo.com', 'Hi there,',
  "One thing I noticed on your current site: on the Contact page the social icons show up as raw code instead of icons, and the 'About Us' menu link just leads back to the home page."),
 ('us', 'desert-luxury-pools', 'Desert Luxury Pools', 'office@desertluxurypools.com', 'Hi there,',
  "One thing I noticed on your current site: the home page still has template leftovers, with the 'Concrete / Gunite Pool Construction' section shown twice, a Financing link that goes nowhere and typos like 'Out experts will contact'. With 116 Google reviews at 4.6, your site should match your reputation."),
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

