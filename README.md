[README.md](https://github.com/user-attachments/files/37056372/README.md)
# Rally Explorer 2027 — Premium World Edition

Application web statique (HTML/CSS/JavaScript), publiable gratuitement avec GitHub Pages.

## Publication GitHub Pages — procédure fiable

1. Téléchargez et décompressez l'archive ZIP sur votre ordinateur.
2. Sur GitHub, créez un dépôt nommé `rally-explorer-2027` (public pour GitHub Free).
3. Ouvrez le dépôt, cliquez **Add file → Upload files**.
4. IMPORTANT : ouvrez le dossier décompressé sur votre ordinateur et glissez **les fichiers et dossiers qu'il contient** dans GitHub. `index.html` doit être directement à la racine du dépôt, au même niveau que `app.js`, `styles.css` et le dossier `data`. Ne déposez pas le dossier `rally-explorer-2027` lui-même comme unique sous-dossier.
5. Cliquez **Commit changes**.
6. Allez dans **Settings → Pages**.
7. Dans **Build and deployment**, choisissez **Deploy from a branch**, branche `main`, dossier `/ (root)`, puis **Save**.
8. Attendez la fin du déploiement dans l'onglet **Actions**. L'adresse sera `https://VOTRE-PSEUDO.github.io/rally-explorer-2027/`.

Si le site affiche 404 : vérifiez que le fichier s'appelle exactement `index.html` (minuscules), qu'il est à la racine, que la branche choisie est bien `main`, et que le dernier déploiement Pages dans **Actions** est vert. Ouvrez ensuite l'URL publiée avec `/` final et faites un rechargement forcé (Ctrl+F5).

Si la page s'ouvre mais affiche « Jeu de démonstration » ou aucun rallye : ouvrez directement `https://VOTRE-PSEUDO.github.io/rally-explorer-2027/data/events.json`. Si ce lien renvoie 404, le dossier `data` n'a pas été envoyé à la racine. Si le JSON s'ouvre, vérifiez la console du navigateur (F12 → Console) et que la connexion internet autorise les ressources Leaflet/OpenStreetMap.

## Données incluses

Le jeu de départ rassemble des épreuves françaises et des calendriers internationaux 2027 publiés : WRC, ARA (États-Unis), CRC (Canada) et NZRC (Nouvelle-Zélande). Les épingles sont des positions de villes/secteurs hôtes, pas les tracés exacts des spéciales. Les calendriers nationaux/régionaux français sont à compléter et vérifier avec les organisateurs et fédérations. Les épreuves non confirmées sont marquées comme telles lorsqu'elles sont connues.

Pour obtenir une couverture plus complète de la France, le script ci-dessous tente d'importer les épreuves du calendrier RallyeGo. Il fusionne maintenant ces données avec les calendriers internationaux au lieu de les effacer.

```bash
python -m pip install requests beautifulsoup4
python scripts/scrape_rallyego.py
```

Le workflow `.github/workflows/refresh-calendar.yml` peut lancer cette mise à jour chaque semaine. Pour l'autoriser : **Settings → Actions → General → Workflow permissions → Read and write permissions**. L'import dépend de la structure et des conditions d'accès du site source ; il faut contrôler le résultat après exécution.

## Fonctions

- Carte monde Leaflet/OpenStreetMap, marqueurs cliquables, recherche et filtres pays/mois/championnat.
- Filtre « mes favoris », bouton retour monde, effacement rapide des filtres et ajustement de la carte aux marqueurs visibles (double-clic sur la carte).
- Calendrier filtrable, fiches rallyes, compte à rebours indicatif et favoris locaux.
- Export des épreuves affichées au format iCalendar (.ics), importable dans Google Calendar, Apple Calendar ou Outlook. Les dates sont estimées à partir du calendrier source : à vérifier avant de planifier un déplacement.
- Partage d'une fiche par lien direct, raccourci clavier `/` pour accéder à la recherche et sauvegarde des favoris/annonces au format JSON.
- Installation comme application web progressive (PWA) sur les navigateurs compatibles ; mise en cache de la coquille de l'application pour réouverture hors ligne. Les fonds de carte et services externes demandent toujours une connexion.
- Carnet local d'engagements/annonces pilotes avec lien source et statut.
- Import GPX : tracé sur carte, distance approximative, dénivelé et profil d'altitude.
- Vue de relief 3D schématique à partir du profil GPX (pas un modèle terrain géographique réel).

## Limites à connaître

- « Tous les rallyes du monde » ne constitue pas un calendrier unique : il existe des centaines d'épreuves nationales, régionales et locales. La base actuelle est une première couverture mondiale, pas un inventaire exhaustif.
- Les listes d'engagés historiques ne sont pas préremplies de manière exhaustive. Elles doivent être importées depuis des listes officielles.
- Les tracés de démonstration éventuels ne sont pas les vraies spéciales. Utilisez des fichiers GPX publics et autorisés pour afficher les vrais parcours.
- Instagram/Facebook ne peuvent pas être surveillés automatiquement sans API et autorisations adaptées.
- Les notifications de départ, chronos et positions GPS en direct ne sont pas simulés : ils nécessitent un flux officiel ou un partenariat avec le chronométreur / l'organisateur.
- Le relief 3D géographique réaliste nécessite un fournisseur de terrain (et souvent une clé API).
