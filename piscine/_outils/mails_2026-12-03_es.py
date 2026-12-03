# Mails vague ESPAGNE du 03/12/2026
import sys, json, html as H; sys.path.insert(0, '/home/claude/goualart/piscine/_outils')
from mail_templates import signature_html, signature_text
OUT = '/tmp/claude-0/-home-claude-goualart/20f307f9-6f41-5d8b-bd76-dab5c9a9188b/scratchpad/mails_es.json'
RAW = 'https://raw.githubusercontent.com/mane458957-maker/goualart/main/'
B = 'font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.6;color:#0b1620'
out = []
for p in json.load(open('/home/claude/goualart/piscine/_outils/prospects_2026_12_03_es.json')):
    if not p['email']: continue
    slug, co, to = p['slug'], p['name'], p['email']
    weak = p['meta_suivi']['point_faible'].replace('« ', '«').replace(' »', '»')
    url = f'https://studio.goual.fr/piscine/{slug}/'
    subj = f'{co}: una web premium para sus piscinas'
    p1 = f"Me he tomado la libertad de rediseñar su web, para mostrarle lo que {co} podría ofrecer a sus clientes:"
    feats = ["el cliente elige el modelo de piscina y el revestimiento", "pasa del día a la noche y enciende los focos", "ve el resultado directamente en una casa"]
    btn = f'Ver la demo de {co}'
    offer = "<b>Oferta actual: 500 € IVA incluido</b>, con retoques según sus preferencias, conexión de su dominio y de su correo; opciones a convenir."
    offer_t = "Oferta actual: 500 € IVA incluido, con retoques según sus preferencias, conexión de su dominio y de su correo; opciones a convenir."
    end = "Quedo a su disposición para comentarlo por teléfono o WhatsApp.<br><br>Un cordial saludo,<br>El equipo de Goual Studio"
    end_t = "Quedo a su disposición para comentarlo por teléfono o WhatsApp.\n\nUn cordial saludo,\nEl equipo de Goual Studio"
    li = ''.join(f'<li>{f}</li>' for f in feats)
    html = (f'<div style="{B};max-width:620px">'
            f'<p>Buenos días:</p><p>{H.escape(p1, False)}</p><ul style="padding-left:20px;margin:0 0 14px">{li}</ul>'
            f'<p style="margin:18px 0"><a href="{url}"><img src="cid:apercu" alt="{H.escape(btn)}" width="560" style="width:100%;max-width:560px;border-radius:12px;border:1px solid #e3e8ee;display:block"></a></p>'
            f'<p style="margin:18px 0"><a href="{url}" style="background:#2bb3c0;color:#fff;text-decoration:none;padding:12px 22px;border-radius:999px;font-weight:bold;display:inline-block">{H.escape(btn, False)}</a></p>'
            f'<p>{H.escape(weak, False)}</p><p>{offer}</p><p>{end}</p>{signature_html("es")}</div>')
    text = f"Buenos días:\n\n{p1}\n" + ''.join(f"- {f}\n" for f in feats) + f"\n{btn}: {url}\n\n{weak}\n\n{offer_t}\n\n{end_t}\n\n{signature_text('es')}\n"
    for bad in ['Mohammed', 'AquaVilla']:
        assert bad not in html + text
    out.append(dict(slug=slug, to=to, subject=subj, html=html, text=text,
                    attachments=[{"filename": "apercu.jpg", "url": RAW + f"piscine/{slug}/apercu.jpg", "contentId": "apercu"},
                                 {"filename": "goual-studio-logo.png", "url": RAW + "img/goual-studio-logo.png", "contentId": "logo"}]))
json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=0)
print(len(out))
