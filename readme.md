# Projet Sweepy - Approche TDD

## Principe du TDD (Test-Driven Development) en Python

Le TDD, ou développement piloté par les tests, consiste à écrire les tests **avant** le code de production. Le cycle se répète en trois étapes, appelé « Red – Green – Refactor » :

1. **Red** : écrire un test qui décrit un comportement attendu. Il échoue, car le code n'existe pas encore ou n'est pas correct.
2. **Green** : écrire le code minimal qui fait passer ce test, sans chercher à être élégant.
3. **Refactor** : améliorer la structure du code (lisibilité, duplication, nommage) tout en gardant tous les tests verts.

### Bénéfices

- **Spécification claire** : les tests documentent le comportement attendu.
- **Confiance pour refactorer** : toute régression est détectée immédiatement.
- **Conception modulaire** : un code difficile à tester est souvent un code trop couplé.
- **Moins de débogage tardif** : les erreurs sont repérées à chaque petit pas.

### Bonnes pratiques

- Un test = un comportement précis, avec un nom explicite (`test_<action>_<contexte>_<résultat>`).
- Avancer par petits pas : un seul test rouge à la fois.
- Ne jamais écrire de code de production sans test qui le réclame.
- Garder les tests rapides et indépendants les uns des autres.

## Mantras de développement

- **DRY** (_Don't Repeat Yourself_) : chaque connaissance doit avoir une représentation unique dans le code. Factoriser la logique dupliquée plutôt que la copier-coller.
- **YAGNI** (_You Aren't Gonna Need It_) : n'implémenter que ce qui est nécessaire maintenant, pas ce qui pourrait servir un jour. Le TDD aide à s'y tenir, car seul le besoin couvert par un test est codé.
- **RTFM** (_Read The F… Manual_) : lire la documentation officielle avant de poser une question ou de réinventer une solution.
- **WTFM** (_Where's The F… Manual_, version humoristique de RTFM) : signale qu'une documentation manque, ou qu'on ne l'a pas trouvée ; à utiliser pour rappeler de la rédiger ou de la compléter.
- **SOC** (_Separation of Concerns_) : séparer les responsabilités (logique métier, accès aux données, affichage…) dans des modules distincts pour faciliter les tests et les évolutions.
- **SPOT** (_Single Point Of Truth_, parfois appelé _Single Source of Truth_) : une information (constante, configuration, règle métier) n'est définie qu'à un seul endroit et référencée ailleurs.

## Le projet Sweepy

Sweepy est une implémentation en Python du jeu de démineur (_Minesweeper_).

### But du jeu

Découvrir toutes les cases ne contenant pas de mine, sans jamais cliquer sur une mine.

- Au départ, une grille de cases masquées contient des mines placées au hasard.
- Révéler une case affiche le nombre de mines présentes dans ses 8 voisines.
- Une case sans mine voisine (0) révèle automatiquement ses voisines, ce qui propage la découverte.
- Une case peut être marquée d'un drapeau pour signaler une mine supposée.
- **Victoire** : toutes les cases sans mine sont révélées.
- **Défaite** : une case contenant une mine est révélée.

Le jeu repose sur de la logique pure (placement des mines, calcul des voisins, propagation des révélations, conditions de victoire et de défaite). Cette logique se prête bien à une approche TDD, car elle peut être testée sans interface graphique.

### Contraintes

- La taille du plateau de jeu est située entre 5 et 20 cases de long et entre 5 et 20 cases de haut.

## Étapes RED
- [ ] créer un tableau carré de 5×5 cases initialisé à 0.
