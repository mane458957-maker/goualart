# Brief prospection Goual Studio — Moyen-Orient — 09/12/2026

Goual Studio crée des sites vitrines premium (démo interactive de piscine) pour des piscinistes. Tu cherches des PROSPECTS et tu rassembles les infos pour générer leur démo (en anglais) et leur écrire. Tu ne contactes personne.

## Outils
- WebSearch pour chercher (essaie aussi des requêtes en arabe : « شركة مسابح », « انشاء مسابح », « تنسيق حدائق ومسابح » + ville). Annuaires utiles : yellowpages-uae.com, yellowpages.com.qa, yellowpages.om, buildeey.com, connect.ae, 2gis, hotfrog, kuwaitlocal, bahrainyellow, muqawil.org, daleeli, etc.
- Pour lire une page : outil Agent avec subagent_type "web-fetch" (donne-lui plusieurs URL et demande les infos exactes : emails, téléphones, WhatsApp, URL absolue du logo d'en-tête, URLs des photos de réalisations, Instagram/Facebook, adresse, services, chiffres, copyright, fautes/bugs visibles). Si tu as WebFetch directement, utilise-le. Le shell n'a PAS accès au web.
- Si un site est illisible par l'outil, essaie http://, www., /contact, /about, ou la version en cache d'un annuaire ; sinon classe-le "AFAIRE" (à vérifier à la main) avec ce que tu sais.

## Critères
Piscinistes / constructeurs de piscines / entreprises piscines + paysagisme, INDÉPENDANTS (pas de franchise, pas de grand groupe ni de filiale de conglomérat, pas de grosse boîte au marketing agressif type Green Creation, Xterior, Desert Grove). Site ancien, bâclé, inachevé (compteurs à 0, liens #, lorem ipsum, fautes, template non nettoyé, Google Sites, Wix gratuit) OU absent (fiche annuaire/Instagram seulement, mais avec un téléphone/WhatsApp). Écarte : sites récents et soignés, simple entretien/nettoyage, vendeurs d'équipements, pages SEO de génération de leads sans société identifiable.

## À éviter : déjà dans le tableau
Fichier d'exclusion : /tmp/claude-0/-home-claude-goualart/af22b6cb-a4c9-5ebf-9f35-33c5caeb8012/scratchpad/exclusion_me.txt (une ligne par entreprise déjà connue : nom | site | pays). Ne propose JAMAIS une entreprise qui y figure (vérifie nom ET domaine), sauf celles que ta mission te demande explicitement de re-vérifier.
Slugs déjà pris : /tmp/claude-0/-home-claude-goualart/af22b6cb-a4c9-5ebf-9f35-33c5caeb8012/scratchpad/slugs.txt

## Ce qu'il faut rendre
Un fichier JSON (liste) au chemin indiqué dans ta mission, réécrit après chaque prospect. Reproduis EXACTEMENT le format des entrées de /home/claude/goualart/piscine/_outils/prospects_2026_12_08.json (lis-en 2-3 : une "OK", une "PAGE", une "ECARTE").
- verdict "OK" : email trouvé SUR LEUR SITE (même domaine que le site, ou gmail/yahoo/hotmail affiché sur le site). `email_verified_on` = URL de la page où tu l'as vu. Email vu seulement dans un annuaire ou sur un autre domaine → `email_other`, `email` = "" et verdict "PAGE".
- verdict "PAGE" : pas d'email fiable, mais téléphone / WhatsApp / formulaire / Instagram.
- verdict "AFAIRE" : site illisible, prospect plausible non vérifié.
- verdict "ECARTE" : name, site, city_sheet, country, phones, remark_fr (raison courte). Mets TOUS ceux examinés et écartés.
Champs clés OK/PAGE : slug (minuscules-tirets, unique, absent de slugs.txt, finissant par la ville/pays ex. « xxx-pools-doha-qatar »), name, mail_name, company, city_sheet, country ("UAE","Qatar","Oman","Saudi","Bahrain","Kuwait"), site, phones, phone, email, email_other, email_verified_on, whatsapp / wa (numéro international sans + si affiché comme WhatsApp, sinon ""), instagram (« instagram.com/xxx · FB facebook.com/yyy »), contact_form, weak_point (UNE phrase anglaise factuelle, avec tact, commençant par « One thing I noticed on your current site: »), remark_fr (français : âge/techno du site, défauts, activité, taille), logo ("MOT<span>MOT</span>"), logo_url (URL ABSOLUE de l'image du logo de l'en-tête ; "" seulement s'il n'y en a aucune), logo_mode ("pastille" si logo coloré/fond blanc ou couleur inconnue, "blanc" si logo blanc), title, desc, city, since ("" si inconnu), zone, address, tagline (2 lignes, 2e en <em>), subtag, eyebrow, h2, lead (faits RÉELS du site), stats (4 paires [valeur, libellé] réelles, pas de chiffres inventés — sinon des mots comme dans l'exemple), svc_h2, cards (4 à 6 triplets [titre, texte, prix] ; prix = "Free consultation" ou "On quotation" ; échapper & en &amp;), zone_html (avec <span data-c="zone">…</span>), foot1, foot2, extra_contact (""), creations (≥ 6 photos RÉELLES de leurs réalisations [titre, lieu, URL absolue] sinon []), send (true si OK, false sinon).

N'invente AUCUN chiffre, aucune photo, aucun email. Termine par un résumé court : nombre OK / PAGE / AFAIRE / ECARTE, avec noms et emails.
