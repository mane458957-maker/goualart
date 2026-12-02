# Prospection Goual Studio — mode d'emploi (pour les tâches programmées)

## Templates
- `piscine/index.html` : template FRANÇAIS (source). `piscine/index-en.html` : template ANGLAIS (généré par make_en.py).
- Tout le contenu client est dans l'objet `CONFIG` + quelques textes HTML remplacés par chaînes exactes.
- Assets partagés : `piscine/frames/`, `piscine/frames-pc/`, `piscine/villa/`, `piscine/formes/`. Une démo vit dans `piscine/<slug>/index.html`
  et doit réécrire les chemins : `"frames/f_"`→`"../frames/f_"`, `"frames-pc/f_"`→`"../frames-pc/f_"`, `src="villa/`→`src="../villa/`, `"formes/`→`"../formes/`.

## Générer une démo
Partir d'un exemple : `exemple_compass.py` (anglais, logo texte), `exemple_eco.py` (français, logo image sur pastille blanche,
vrais modèles shape 6 aux dimensions L×W, 8 photos créations), `exemple_np.py` (français, logo texte, 6 photos).
Règles : vérifier chaque remplacement (afficher « INTROUVABLE » si absent) ; logo inconnu (couleur) → logo TEXTE ;
moins de 6 photos de réalisations → `creations: []` ; pas d'email → `email: ""` (le formulaire lance un appel) ;
garder `demoReviews: true` (avis d'exemple marqués) ; `score` seulement si la note Google est connue.

## Logo : OBLIGATOIRE (règle du 25/11/2026)
Toujours récupérer l'URL absolue du logo de l'en-tête de leur site et la passer à `gen.py` via
`"logo": {"url": "https://…/logo.png", "mode": "pastille"}` (logo coloré ou à fond blanc → pastille blanche)
ou `"mode": "blanc"` (logo blanc, souvent la version du pied de page, affiché sans filtre). Couleur inconnue → pastille.
Logo texte (`logoHtml` seul) UNIQUEMENT si le site n'a aucune image de logo ; gen.py affiche alors un avertissement.
Quand tu délègues la recherche à des agents, demande-leur explicitement ce champ `logo`.

## Aperçu pour le mail
Capture Playwright (Chrome `/usr/bin/google-chrome`, flags `--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader --allow-file-access-from-files`) :
1280×800, haut de page + section `#config` (forcer `st.night=1;st.nightT=1;st.lights=1;st.lightsT=1;st.sht-=5`), empiler, redimensionner 900 px, JPEG q78 (< 200 Ko)
→ `piscine/<slug>/apercu.jpg`. Dans le mail : pièce jointe inline `contentId:"apercu"` via
`https://raw.githubusercontent.com/mane458957-maker/goualart/main/piscine/<slug>/apercu.jpg` (pousser avant d'envoyer),
logo signature `contentId:"logo"` via `.../main/img/goual-studio-logo.png`.

## Mail
Expéditeur : `Goual Studio <contact@goual.fr>` (Resend, domaine vérifié). Lien démo : `https://studio.goual.fr/piscine/<slug>/`.
Signature : voir `mail_templates.py` (en = Moyen-Orient +971 50 315 4697 ; fr = France +33 6 59 03 94 38 ; site affiché goual.fr).
Prix : Émirats AED 2,500 ; France 500 € TTC (retouches incluses, connexion du nom de domaine et du mail, options à discuter).
Structure : salutation → « j'ai pris la liberté de refaire votre site » + ce que fait la démo → aperçu cliquable → bouton démo
→ offre → (Dubaï : rendez-vous en personne possible) → signature. Un point concret de leur site actuel si utile, avec tact.


## Signature : JAMAIS de prénom
Ne jamais écrire « Mohammed » ni « Mohammed Goual » dans les mails ou messages (demande du 25/11/2026).
Fin de mail FR : « Bien cordialement,<br>L'équipe Goual Studio » ; EN : « Best regards,<br>The Goual Studio team ». Puis la signature de mail_templates.py.

## Espagne (ajout du 02/12/2026)
- Template ESPAGNOL : `piscine/index-es.html` (généré par `make_es.py` depuis `index.html` ; relancer make_es.py si index.html change).
- `gen.py` : `"lang": "es"` → part de index-es.html. Champ obligatoire `es_places` (6 villes/quartiers réels de la zone du client, remplacent les villes d'exemple Marbella, Mijas… des avis et créations). Prix des cartes : « Presupuesto gratis » / « Bajo presupuesto ». Dimensions en mètres avec virgule (« 8 × 4 m », « 9 × 4,5 m »).
- Vérifier qu'il ne reste ni français, ni « AquaVilla », ni villes d'exemple incohérentes avec la région du client.
- Mail : signature `mail_templates.py` langue "es" (+33 6 59 03 94 38). Vouvoiement espagnol (usted). Objet « <Empresa>: una web premium para sus piscinas ». Corps : « Buenos días: Me he tomado la libertad de rediseñar su web… » + ce que fait la démo + aperçu cliquable + bouton « Ver la demo de <Empresa> » + « Oferta actual: 500 € IVA incluido, con retoques según sus preferencias, conexión de su dominio y de su correo; opciones a convenir » + un point faible concret avec tact + « Quedo a su disposición para comentarlo por teléfono o WhatsApp. » + « Un cordial saludo,<br>El equipo de Goual Studio » + signature.
