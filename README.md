# Carnet de salle

Carnet d'entraînement de musculation, en appli web installable (PWA) : séances chronométrées, charge, reps et sensation par série, bilan de fin de séance, historique modifiable, progrès et objectifs.

- Tout fonctionne hors ligne, les données restent sur le téléphone (localStorage).
- Sauvegarde et restauration : roue dentée > Télécharger / Importer (fichier JSON).
- Installation sur Android : ouvrir le site dans Chrome > menu ⋮ > « Installer l'application ».

Pour publier une mise à jour : modifier `index.html`, puis changer `VERSION` dans `sw.js` pour que les téléphones la récupèrent.

Polices Geist et Geist Mono sous licence SIL OFL (voir `fonts/LICENSE-OFL.txt`).
