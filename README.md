# Rally Explorer 2027 — Premium

Application web statique, sans serveur, conçue pour être publiée sur GitHub Pages.

## Démarrer en local
Ouvre `index.html` via un petit serveur local (recommandé) :
```bash
python -m http.server 8000
```
Puis visite http://localhost:8000.

## Publier sur GitHub Pages
1. Crée un dépôt GitHub (par ex. `rally-explorer-2027`).
2. Envoie tout le contenu de ce dossier à la racine du dépôt.
3. Dans **Settings → Pages**, choisis **Deploy from a branch**, branche `main`, dossier `/ (root)`.
4. Enregistre. GitHub publiera le site.

## Importer le calendrier complet RallyeGo
Le calendrier fourni dans `data/events.json` est un petit jeu de démonstration. Pour reconstruire le JSON depuis la page RallyeGo :
```bash
python -m pip install requests beautifulsoup4
python scripts/scrape_rallyego.py
```
Le script ne collecte que les lignes dont la discipline est un rallye. Vérifie les dates et liens avant publication ; le site source peut modifier sa structure ou ses conditions d'accès. Le géocodage est laissé vide : les points exacts doivent être renseignés avant d'être affichés sur la carte.

## Fonctionnalités
- Carte Leaflet + fond OpenStreetMap, recherche, filtres, fiches et géolocalisation navigateur.
- Calendrier filtrable.
- Carnet local d'annonces pilotes / engagements, avec URL source et statut.
- Import GPX : tracé sur carte, distance approximative, dénivelé positif et profil d'altitude.
- Vue 3D schématique du profil altimétrique. Ce n'est pas un modèle numérique de terrain géographique.
- Favoris et annonces conservés dans `localStorage` sur l'appareil.

## Limites importantes
- Pas de surveillance automatique Instagram/Facebook : les plateformes limitent l'accès automatisé et nécessitent des API/autorisations. Le carnet permet de centraliser les liens publics.
- Pas de listes officielles pré-remplies : importer les documents publiés par les organisateurs.
- Les tracés GPX doivent provenir de sources autorisées. Ne pas publier de roadbooks ou données sensibles non destinés au public.
- Le fond OpenStreetMap requiert une connexion internet et respecte sa politique d'utilisation.
- Les tuiles de relief 3D photoréalistes nécessitent un fournisseur de données terrain et une clé API.

## Carte mondiale et fiches enrichies
La carte démarre en vue monde et chaque point ouvre la fiche du rallye. Les fiches disposent de deux panneaux :
- engagés historiques (quand une liste est renseignée dans `past_entries`) ;
- spéciales et visualisation de profil 3D schématique à partir des points d'altitude.

**Important :** les quelques listes d'équipages fournies sont des exemples historiques partiels et ne constituent pas une liste officielle exhaustive. Les spéciales incluses sont des tracés de démonstration, pas des itinéraires réels. Remplace-les par des données vérifiées / GPX officiels avant publication. Le script RallyeGo d'origine ne géocode pas encore automatiquement chaque épreuve.
