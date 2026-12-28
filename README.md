# Portfolio de Mohammad Alsayyed Ahmad

Site statique (Astro), en français à la racine et en anglais sous `/en/`. Aucun cookie, aucun traceur.

## Modifier le site

| Je veux changer | Fichier |
|---|---|
| Un texte | `src/content/fr.json` et `src/content/en.json` |
| Les couleurs, la mise en page | `src/styles/site.css` |
| Les CV à télécharger | `cv/make_cv.py`, puis `cv/build.sh` (XeLaTeX, polices Carlito et Caladea) |

```bash
npm install
npm run dev      # aperçu local sur http://localhost:4321
npm run build    # version finale dans dist/
npm run check:private   # refuse téléphone, adresse et détails internes
```

## Mettre en ligne

1. Créer un dépôt **public** vide sur GitHub, par exemple `portfolio`.
2. Dans ce dossier :
   ```bash
   git remote add origin https://github.com/<ton-compte>/portfolio.git
   git push -u origin main
   ```
3. Sur GitHub : Settings > Pages > Source : **GitHub Actions**.
4. Relancer le workflow « Deploy to GitHub Pages » depuis l'onglet Actions si le premier passage a échoué avant l'étape 3.

Le site est alors sur `https://<ton-compte>.github.io/portfolio/`. Avec un dépôt nommé `<ton-compte>.github.io`, il est à la racine.

Chaque `git push` sur `main` met le site à jour.
