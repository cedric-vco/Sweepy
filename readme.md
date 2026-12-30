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
- Le nombre de mines est min 1/5 du tableau et max 1/3 du tableau.
- Stack technique : TUI avec `colorama`, GUI `tkinter` (plus tard).
- Architecture : moteur (logique pure, pas de POO), TUI, GUI. Les trois utilisent le même moteur.

## Règles TDD pour Sweepy

### KISS/YAGNI sans casser la garantie anti-régression

#### 1. Cycle strict

**RED** (test qui échoue) → **GREEN** (code minimal) → **REFACTOR** (amélioration, tests toujours verts).

Chaque cycle doit respecter cet ordre sans exception.

#### 2. KISS/YAGNI s'appliquent à l'implémentation, pas au contrat de test

Commence avec la structure la plus simple possible (ex. `grille[l][c] = 0`), sans anticiper une évolution future.

**YAGNI ≠ ignorer le RED**. Si un RED demande des paramètres, tu les ajoutes. Mais tu n'ajoutes pas de fonction « au cas où » elle servirait un jour.

#### 3. Teste directement tant que c'est possible

Pas besoin d'une fonction d'accès (`valeur()`) dès le RED 1 « au cas où ».

Introduis-la **seulement au RED où elle devient réellement nécessaire** (par exemple, au moment d'ajouter les tuples pour l'état des cases).

**Exemple** :
- RED 1 : `assert grille == [[0]*5 for _ in range(5)]` ✓ (accès direct)
- RED 2 : `placer_mine(grille, 2, 2); assert grille[2][2] == 9` ✓ (accès direct)
- RED 4 (tuples) : `assert valeur(grille, 2, 2) == 9` ✓ (API introduite au moment où elle devient indispensable)

#### 4. Ne jamais créer de fixture « anticipée »

Une fixture peut varier les **données** (grille vide, grille avec mines, ...), jamais le **schéma de structure**.

**Interdit** : `@pytest.fixture def grille_tuple_ready(): return [[(0, "H") for _ in range(5)] for _ in range(5)]` (anticipation de RED 4)

**Autorisé** : `@pytest.fixture def grille(): return init_minefield()` (utilise le code réel)

#### 5. Quand la structure interne change

(Ex. : introduction des tuples au RED 4)

**Faire en même temps, au moment du REFACTOR** :

1. Modifier le code de production.
2. Modifier les fixtures pour refléter la nouvelle structure réelle.
3. Modifier les anciens tests pour qu'ils passent par l'**API d'accès** plutôt que par l'index brut.

#### 6. Règle d'or : changer le quoi ou le comment ?

Est-ce qu'on change la **propriété vérifiée** (le quoi) ou seulement la **façon d'y accéder** (le comment) ?

- **Changer le comment** pour suivre une évolution réelle du code → refactor **légitime**.
- **Changer le quoi** pour faire passer un test → **interdit**, ça viole la garantie TDD.

#### 7. Après un refactor de structure

Relancer **toute la suite de tests**.

Tout échec au-delà du changement attendu = **vraie régression à traiter**, pas dommage collatéral.

---

## Étapes de développement

### Étapes RED

- [ ] Étape 1 : Grille (création, dimensions, lecture)
  - [ ] RED 1: Créer une grille carrée 5×5 initialisée à 0.
  - [ ] RED 2: Créer une grille rectangle x×y initialisée à 0. 
  - [ ] RED 3: Tester les limites (introduction à `pytest.parametrize`).
  - [ ] RED 4: Refuser les limites **invalides** (introduction à `pytest.raises`).
- [ ] Étape 2: Placer les mines
  - [ ] RED 5: Placer une mine sur le plateau.
  - [ ] RED 6: Placer plusieurs mines sur le plateau.
  - [ ] RED 7: Placer *aléatoirement* **plusieurs** mines sur le plateau.
  - [ ] RED 8: On évite de placer une mine sur la position initiale (première case à révéler).
  - [ ] RED 9: Tester la contrainte min 1/5, max 1/3 de mines sur le plateau.
  - [ ] RED 10: Tester les limites de placement de mines.

> [!WARNING]
> Il est temps de refactorer. Le code devient conséquent, il est nécessaire de faire un peu de ménager et d’améliorer la visibilité du code, autant des tests que du moteur.

- [ ] Étape 3: Calculer le nombre de mines dans le voisinage.
  - [ ] RED 11: Compter le nombre de mines dans le voisinage d’une cellule.

- [ ] Étape 4: Révéler les mines.
  - [ ] REFACTOR: Intégrer le statut de la cellule: H pour *caché*, R pour *révélé*, F pour *drapeau*.
  - [ ] RED 12: "Révéler" une case (le passer en *R* et stocker le compte à la place du *0*).
  - [ ] RED 13: Refuser de révéler une cellule déjà révélée (ValueError).
  - [ ] RED 14: Refuser de révéler une cellule hors limites.
  - [ ] RED 15: Révélation en cascade pour les cellules à 0 dans le voisinage.
  - [ ] RED 16: Révéler une mine les révèle toutes. (=> fin du jeu).
  
- [ ] Étape 5: Marquer une mine.
  - [ ] RED 17: Marquer une cellule. Décompte un drapeau. (YAGNI, le décompte est nécessaire plus tard)
  - [ ] RED 18: Retirer le drapeau d’une cellule. (retour HIDDEN et incrémentation des drapeaux (YAGNI))
  - [ ] RED 19: Refuser de flag une cellule révélée (ValueError)
  - [ ] RED 20: Refuser de flag une cellule hors limites.
  - [ ] RED 21: Refuser d’unflag une cellule non marquée.

- [ ] Étape 6: Condition de victoire.
  - [ ] RED 22: fin du jeu si toutes les mines sont marquées.
  - [ ] RED 23: fin du jeu si une mine est révélée.
  - [ ] RED 24: Décompter un drapeau dès qu’il est posé.
  - [ ] RED 25: Recompter un drapeau s’il est récupéré.
  - [ ] RED 26: Refuser de flag une cellule si le compteur de drapeaux est à 0.
  - [ ] RED 27: Refuser de reveal une cellule marquée.
  - [ ] RED 28: Refuser d’unflag si cellule révélée.
