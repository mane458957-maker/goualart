# Génère les démos garage : python3 garage/_outils/gen.py   (logo.png transparent, clair, dans garage/<slug>/)
import os,html,urllib.parse
from garages import G
from garages_en import G as GE
from garages_sa import G as GS
from garages_be import G as GB
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));e=lambda s:html.escape(s,quote=True).replace("&#x27;","’")
T={"fr":dict(m="maquette Goual Studio",og="maquette de site par Goual Studio",d='Maquette proposée par <a href="https://goual.fr">Goual Studio</a>. Ce n’est pas le site officiel du garage.',a="On trouve la panne",b="On la répare",c="Vous reprenez la route",bref="En bref",et="Et aussi",rdv="Prenez rendez-vous",iti="Voir l’itinéraire",n="Votre nom",t="Votre téléphone",v="Votre véhicule",q="Votre demande",go="Demander un rendez-vous",f="Maquette Goual Studio pour",w="Parler à Goual Studio sur WhatsApp",cr="Crédits",note="Ceci est une maquette : rien n’est envoyé. Sur le vrai site, la demande arrive dans la boîte mail du garage.",wa="33659039438",ph="Classe C 220 d, 2019"),
"en":dict(m="Goual Studio concept",og="website concept by Goual Studio",d='Concept by <a href="https://goual.fr">Goual Studio</a>. This is not the garage’s official website.',a="We find the fault",b="We fix it",c="You’re back on the road",bref="At a glance",et="Also available",rdv="Book your visit",iti="Get directions",n="Your name",t="Your phone",v="Your car",q="Your request",go="Request an appointment",f="Goual Studio concept for",w="Message Goual Studio on WhatsApp",cr="Credits",note="This is a concept: nothing is sent. On the live website, the request goes to the garage’s inbox.",wa="971503154697",ph="C 200, 2021")}

IMG=["0050","0074","0096","0110"]
def page(g):
    L=g.get("lang","fr");t=T[L];tel=g["tel"].replace(" ","") if g["tel"][0]=="+" else "+33"+g["tel"].replace(" ","")[1:];maps="https://www.google.com/maps/search/?api=1&query="+urllib.parse.quote(" ".join([g["nom"]]+g["adr"]))
    svc="".join(f'<li>{e(a)}</li>' for a,_,_ in g["four"])
    rows="".join(f'<article><figure><img src="../base/img/services/{i}.webp" alt="" loading="lazy" width="1200" height="675"></figure><div><h3>{e(h)}</h3><p>{e(d)}</p></div></article>' for i,(_,h,d) in zip(IMG,g["four"]))
    facts="".join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a,b in g["facts"])
    hor="<dl>"+"".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a,b in g["hor"])+"</dl>" if g["hor"] else ""
    more="".join(f"<li>{e(m)}</li>" for m in g["more"])
    return f'''<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#07090d">
<title>{e(g["nom"])} | {e(g["h1"])} ({t["m"]})</title>
<meta property="og:title" content="{e(g["nom"])}{" :" if L=="fr" else ":"} {t["og"]}">
<meta property="og:image" content="https://studio.goual.fr/garage/{g["slug"]}/apercu.jpg">
<link rel="stylesheet" href="../base/css/hero.css">
<link rel="stylesheet" href="../base/css/site.css?v=3">
<style>:root{{--accent:{g["accent"]}}}</style>
</head>
<body>
<p class="demo" style="margin:0">{t["d"]}</p>

<section class="msh" id="ms-hero" aria-label="{e(g["nom"])}">
  <div class="msh-stage">
    <div class="msh-media" aria-hidden="true"></div>
    <div class="msh-ui msh-behind">
      <div class="msh-texts">
        <article class="msh-text"><h1>{e(g["h1"]).replace("Mercedes-Benz","<span class=nw>Mercedes-Benz</span>")}</h1></article>
        <article class="msh-text"><h2>{t["a"]}</h2></article>
        <article class="msh-text"><h2>{t["b"]}</h2><ul class="msh-svc">{svc}</ul></article>
        <article class="msh-text"><h2>{t["c"]}</h2></article>
      </div>
    </div>
    <div class="msh-front" aria-hidden="true"></div>
    <div class="msh-ui">
      <header class="msh-head"><img src="logo.png" alt="{e(g["nom"])}"><a class="call" href="tel:{tel}">{g["tel"]}</a></header>
      <div class="msh-fuel" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 21V5a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2v16M2.5 21h14M7 6.5h5v4H7zM15 12h1.5a1.5 1.5 0 0 1 1.5 1.5V17a1.6 1.6 0 0 0 3.2 0V9.2L18 6"/></svg><b>E</b><span><i></i></span><b>F</b></div>
      <div class="msh-speed" aria-hidden="true"><b>0</b><span>km/h</span></div>
    </div>
  </div>
</section>

<main>
  <div class="wrap">
    <section class="intro"><h2 class="big">{e(g["intro"])}</h2><p>{e(g["txt"])}</p></section>
    <section class="facts" aria-label="{t["bref"]}">{facts}</section>
    <section class="svc" id="services">{rows}</section>
    <section class="more"><h3>{t["et"]}</h3><ul>{more}</ul></section>
  </div>
  <section class="contact" id="contact"><div class="wrap">
    <div><h2 class="big">{t["rdv"]}</h2>
      <address><a class="tel" href="tel:{tel}">{g["tel"]}</a><br>{e(g["adr"][0])}<br>{e(g["adr"][1])}<br><a class="lnk" href="{e(maps)}">{t["iti"]}</a></address>
      {hor}</div>
    <form id="rdv"><label>{t["n"]}<input name="nom" autocomplete="name" required></label><label>{t["t"]}<input name="tel" type="tel" autocomplete="tel" required></label><label>{t["v"]}<input name="auto" placeholder="{t["ph"]}"></label><label>{t["q"]}<textarea name="msg"></textarea></label><button class="btn" type="submit">{t["go"]}</button><p class="note" role="status"></p></form>
  </div></section>
</main>
<footer><div class="wrap"><span>{t["f"]} {e(g["nom"])}, {e(g["ville"])}</span><a href="https://wa.me/{t["wa"]}">{t["w"]}</a><a href="../base/credits.html">{t["cr"]}</a></div></footer>
<script>window.MSH_SIGN='logo.png';document.getElementById('rdv').addEventListener('submit',function(ev){{ev.preventDefault();this.querySelector('.note').textContent='{t["note"]}';}});</script>
<script src="../base/js/scene-images.js" defer></script>
<script src="../base/js/hero.js" defer></script>
</body>
</html>
'''
if __name__=="__main__":
    for g in G+GE+GS+GB:
        assert os.path.exists(f'{R}/{g["slug"]}/logo.png'),g["slug"]
        open(f'{R}/{g["slug"]}/index.html','w').write(page(g));print(g["slug"])
