# Animation Spatiale & Vaisseau (Projet NSI)

Prototype d'animation graphique en 2D réalisé en classe de Terminale dans le cadre de la spécialité **Numérique et Sciences Informatiques (NSI)**. 

L'objectif de ce projet était de simuler un effet de déplacement à grande vitesse dans l'espace (tunnel d'étoiles) avec un vaisseau affiché à l'écran, en appliquant la **Programmation Orientée Objet (POO)** et la **trigonométrie** en Python.

## Concepts et fonctionnalités

* **Programmation Orientée Objet :** Création d'une classe `Etoile` gérant individuellement les propriétés de chaque particule (angle, distance au centre, vitesse, longueur de traînée) et son cycle de vie (`reset()`, `deplacer()`, `dessiner()`).
* **Mathématiques & Trigonométrie :** Utilisation du module `math` (`radians`, `cos`, `sin`) pour calculer la trajectoire radiale de 150 étoiles depuis le centre de la fenêtre.
* **Effet de profondeur :** Changement dynamique de la couleur des traînées selon la distance par rapport au centre (rouge puis bleu) et ajustement de l'épaisseur du trait selon la vitesse.
* **Rendu graphique fluide :** Désactivation du rafraîchissement automatique avec `tracer(0, 0)` et mise à jour manuelle par image via `update()`.
* **Sprite personnalisé :** Chargement de l'image `SQL.GIF` (visuel du vaisseau spatial) sur une tortue dédiée.

## Prérequis et lancement

Le script utilise uniquement la bibliothèque standard de **Python 3** (`turtle`, `random`, `math`). Aucune installation supplémentaire n'est nécessaire.

1. Placer le script `space_animation.py` et le fichier image `SQL.GIF` dans le même dossier.
2. Lancer le programme depuis un terminal :

```bash
python space_animation.py