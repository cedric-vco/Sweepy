# Sweepy : apprendre le TDD en Python

## 1. Présentation du projet

**Sweepy** est un jeu de démineur (*Minesweeper*) développé en Python. Son objectif pédagogique est de découvrir le **Test-Driven Development (TDD)** en construisant progressivement un programme fonctionnel, testable et maintenable.

### But du jeu

Une grille contient des mines cachées. Le joueur révèle des cellules pour découvrir leur contenu et place des drapeaux sur les mines supposées.

- Une cellule révélée indique le nombre de mines présentes parmi ses huit voisines.
- Lorsqu'une cellule n'a aucune mine voisine, la révélation se propage aux cellules voisines concernées.
- Une cellule peut être cachée, révélée ou marquée d'un drapeau.
- **Victoire : toutes les mines sont correctement marquées** (voir cycle 22).
- **Défaite : une mine est révélée** (voir cycle 23).
- La première cellule révélée ne doit pas contenir de mine.

### Contraintes

- Largeur et hauteur du plateau : de **5 à 20 cellules**, incluses.
- Nombre de mines : au minimum **1/5** et au maximum **1/3** du nombre de cellules, en respectant des quantités entières.
- Moteur de jeu : fonctions Python, sans programmation orientée objet imposée.
- Interfaces : moteur indépendant de l'affichage, puis interface en terminal (TUI, éventuellement avec `colorama`) et interface graphique Tkinter.
- Tests : `pytest`.

**Priorité :** construire et tester le moteur avant de développer une interface. L'interface doit utiliser le moteur, sans recopier sa logique.

## 2. Mantras de développement

- **KISS** (*Keep It Simple, Stupid*) : choisir la solution la plus simple qui répond au besoin présent.
- **DRY** (*Don't Repeat Yourself*) : éviter de dupliquer une même connaissance ou règle métier.
- **YAGNI** (*You Aren't Gonna Need It*) : ne pas anticiper les fonctionnalités qui ne sont pas encore demandées.
- **RTFM** (*Read The F… Manual*) : apprendre à consulter la documentation officielle.
- **WTFM** (*Where's The F… Manual?*) : rappeler avec humour l'importance d'une documentation disponible et claire.
- **SOC** (*Separation of Concerns*) : séparer moteur, tests et interfaces.
- **SPOT** (*Single Point Of Truth*) : définir chaque information ou règle métier à un seul endroit.

Ces principes ne sont pas des prétextes pour compliquer le programme. Appliquez-les lorsqu'ils répondent à un besoin réel.

## 3. Comprendre le TDD

Le TDD consiste à écrire **un test avant le code de production** correspondant.

1. **RED** : écrire un test décrivant un comportement précis. Vérifier qu'il échoue pour la bonne raison.
2. **GREEN** : écrire le minimum de code nécessaire pour le faire passer.
3. **REFACTOR** : améliorer la structure sans changer le comportement. Tous les tests doivent rester verts.

Recommencer ce cycle pour chaque nouveau comportement.

### Pourquoi pratiquer le TDD ?

- Les tests précisent les comportements attendus.
- Les erreurs apparaissent au plus près de leur introduction.
- Les tests protègent les comportements existants pendant les refactorings.
- Le code est conçu progressivement, en fonction de besoins observables.

### Règles de travail

1. **Un comportement nouveau, un RED à la fois.** Évitez d'écrire tous les tests d'un chapitre avant de coder.
2. **Ne codez pas une fonctionnalité sans test qui la demande.**
3. **Vérifiez la raison de l'échec.** Un test qui échoue à cause d'une faute de syntaxe ne démontre pas le comportement recherché.
4. **GREEN n'est pas le moment de perfectionner le code.** Cherchez d'abord la solution minimale.
5. **Refactorisez avec une suite de tests verte.** Relancez toute la suite après une modification structurelle.
6. **N'anticipez pas les structures de données.** Commencez simplement, puis faites-les évoluer lorsqu'un besoin réel apparaît.
7. **Les fixtures suivent le code réel.** Elles peuvent varier les données, mais ne doivent pas imposer une structure future qui n'existe pas encore.
8. **Préservez le contrat des tests.** Lorsqu'une structure change, adaptez la manière d'accéder à l'information, pas la propriété que le test vérifie.
9. **Les tests restent rapides, indépendants et explicites.** Utilisez des noms qui décrivent le comportement.
10. **Enregistrez régulièrement votre progression avec Git.** Les commits RED, GREEN et REFACTOR peuvent être distincts.

### Mode d'emploi des exercices

Chaque cycle fournit un **objectif**, une consigne **RED**, une cible **GREEN** et une piste **REFACTOR**. Les tests et les implémentations ne sont volontairement pas fournis : **c'est à vous de les écrire**.

Après chaque GREEN ou REFACTOR, exécutez tous les tests précédents. Un point de reprise `etape-XX` correspond à l'état attendu **à la fin** du cycle XX.

---

## 4. Parcours TDD : le moteur de Sweepy

### Chapitre 1 : créer le champ de mines

#### Cycle 01 : une grille carrée 5 × 5

- **RED :** écrire un test exigeant qu'`init_minefield()` crée une grille de 5 lignes et 5 colonnes, dont toutes les valeurs initiales sont `0`.
- **GREEN :** produire cette grille avec le code le plus simple possible.
- **REFACTOR :** améliorer la lisibilité sans généraliser prématurément.
- **Reprise :** `etape-01`.

#### Cycle 02 : une grille rectangulaire

- **RED :** tester une grille dont la largeur et la hauteur sont différentes.
- **GREEN :** faire accepter `width` et `height` à `init_minefield()`.
- **REFACTOR :** supprimer les répétitions éventuelles et conserver la compatibilité avec le cycle 01.
- **Reprise :** `etape-02`.

#### Cycle 03 : plusieurs dimensions autorisées

- **RED :** tester plusieurs couples de dimensions valides, notamment les bornes autorisées. Découvrir `pytest.mark.parametrize`.
- **GREEN :** satisfaire les comportements testés, sans fonctionnalité supplémentaire.
- **REFACTOR :** simplifier les tests répétitifs.
- **Reprise :** `etape-03`.

#### Cycle 04 : dimensions invalides

- **RED :** tester le refus des dimensions inférieures à 5 ou supérieures à 20. Découvrir `pytest.raises` et `ValueError`.
- **GREEN :** faire respecter les limites.
- **REFACTOR :** regrouper les validations sans masquer les règles métier.
- **Reprise :** `etape-04`.

### Chapitre 2 : placer les mines

#### Cycle 05 : placer une mine

- **RED :** tester le placement d'une mine à une position choisie et vérifier que les autres cellules restent inchangées.
- **GREEN :** réaliser le placement avec `place_mine()`.
- **REFACTOR :** clarifier les coordonnées et les noms.
- **Reprise :** `etape-05`.

#### Cycle 06 : placer plusieurs mines

- **RED :** tester le placement de plusieurs mines à des positions connues.
- **GREEN :** introduire `place_mines()`.
- **REFACTOR :** réutiliser les comportements existants lorsque c'est pertinent.
- **Reprise :** `etape-06`.

#### Cycle 07 : placement aléatoire

- **RED :** vérifier qu'un nombre demandé de mines est placé à des positions distinctes. Prévoir des tests reproductibles.
- **GREEN :** implémenter le placement aléatoire.
- **REFACTOR :** isoler ce qui dépend du hasard afin de conserver des tests fiables.
- **Reprise :** `etape-07`.

#### Cycle 08 : protéger la première cellule

- **RED :** vérifier qu'une position désignée comme premier clic ne reçoit jamais de mine.
- **GREEN :** permettre d'exclure cette position lors du placement.
- **REFACTOR :** clarifier la sélection des positions admissibles.
- **Reprise :** `etape-08`.

#### Cycle 09 : limiter le nombre de mines

- **RED :** tester que le nombre de mines respecte un minimum de **1/5** et un maximum de **1/3** du nombre de cellules. Inclure des tailles de grilles pour lesquelles ces proportions ne donnent pas des nombres entiers et vérifier les valeurs limites admissibles.
- **GREEN :** respecter ces contraintes pour toutes les dimensions valides.
- **REFACTOR :** rendre les règles de validation faciles à lire et à maintenir.
- **Reprise :** `etape-09`.

#### Cycle 10 : rejeter les placements impossibles

- **RED :** tester les coordonnées hors grille, les positions indisponibles et les demandes de placement impossibles.
- **GREEN :** refuser les opérations invalides de manière cohérente.
- **REFACTOR :** mutualiser les vérifications utiles et relancer toute la suite de tests.
- **Reprise :** `etape-10`.

### Chapitre 3 : explorer le voisinage

#### Cycle 11 : compter les mines voisines

- **RED :** tester le nombre de mines autour d'une cellule au centre, sur un bord et dans un coin, ainsi que le cas sans mine voisine.
- **GREEN :** implémenter `count_neighboring_mines()` pour les huit positions voisines possibles.
- **REFACTOR :** simplifier le parcours du voisinage et éviter les répétitions.
- **Reprise :** `etape-11`.

### Chapitre 4 : révéler les cellules

**Refactoring préparatoire : représentation des cellules.** Introduire les états caché (`H`), révélé (`R`) et marqué (`F`) au moment où leur utilisation devient nécessaire. Faire évoluer la structure interne, les fixtures et les tests existants sans changer les comportements déjà validés. Vérifier que toute la suite reste verte.

#### Cycle 12 : révéler une cellule

- **RED :** tester qu'une cellule cachée peut devenir révélée et que son nombre de mines voisines est accessible.
- **GREEN :** implémenter `reveal_cell()`.
- **REFACTOR :** distinguer l'état de la cellule de sa valeur métier.
- **Reprise :** `etape-12`.

#### Cycle 13 : ne pas révéler deux fois

- **RED :** tester le refus d'une seconde révélation de la même cellule, avec `ValueError`.
- **GREEN :** respecter ce comportement.
- **REFACTOR :** clarifier les transitions d'état.
- **Reprise :** `etape-13`.

#### Cycle 14 : révélation hors limites

- **RED :** tester le refus des coordonnées invalides lors d'une révélation.
- **GREEN :** ajouter la validation nécessaire.
- **REFACTOR :** réutiliser les vérifications pertinentes.
- **Reprise :** `etape-14`.

#### Cycle 15 : révélation en cascade

- **RED :** tester la propagation à partir d'une cellule sans mine voisine, son arrêt aux bonnes limites et l'absence de traitement infini.
- **GREEN :** implémenter la cascade.
- **REFACTOR :** simplifier le parcours et éviter les visites inutiles.
- **Reprise :** `etape-15`.

#### Cycle 16 : révéler une mine

- **RED :** tester qu'une mine révélée entraîne la révélation de toutes les mines restantes.
- **GREEN :** implémenter ce comportement de fin de partie.
- **REFACTOR :** isoler la logique de révélation globale.
- **Reprise :** `etape-16`.

### Chapitre 5 : marquer les mines

#### Cycle 17 : poser un drapeau

- **RED :** tester qu'une cellule cachée peut être marquée et passe à l'état `F`.
- **GREEN :** implémenter `flag_cell()`.
- **REFACTOR :** rendre explicites les transitions d'état.
- **Reprise :** `etape-17`.

#### Cycle 18 : retirer un drapeau

- **RED :** tester qu'une cellule marquée redevient cachée lorsque son drapeau est retiré.
- **GREEN :** implémenter le retrait du drapeau.
- **REFACTOR :** éviter de dupliquer la logique de marquage.
- **Reprise :** `etape-18`.

#### Cycle 19 : interdire le marquage d'une cellule révélée

- **RED :** tester qu'une cellule révélée ne peut pas recevoir de drapeau (`ValueError`).
- **GREEN :** refuser l'opération.
- **REFACTOR :** clarifier les préconditions.
- **Reprise :** `etape-19`.

#### Cycle 20 : interdire le marquage hors grille

- **RED :** tester des coordonnées de marquage invalides.
- **GREEN :** refuser l'opération.
- **REFACTOR :** harmoniser les validations de coordonnées.
- **Reprise :** `etape-20`.

#### Cycle 21 : interdire le retrait d'un drapeau inexistant

- **RED :** tester le retrait d'un drapeau sur une cellule qui n'est pas marquée.
- **GREEN :** refuser cette opération.
- **REFACTOR :** rendre les transitions autorisées plus lisibles.
- **Reprise :** `etape-21`.

### Chapitre 6 : terminer une partie

#### Cycle 22 : détecter la victoire

- **RED :** tester qu'une partie est gagnée **si et seulement si toutes les mines sont correctement marquées**. Tester aussi une mine oubliée et un drapeau mal placé.
- **GREEN :** implémenter `is_won()`.
- **REFACTOR :** rendre la condition de victoire explicite et facilement testable.
- **Reprise :** `etape-22`.

#### Cycle 23 : détecter la défaite

- **RED :** tester qu'une mine révélée entraîne la défaite et qu'une partie sans mine révélée n'est pas perdue.
- **GREEN :** implémenter `is_lost()`.
- **REFACTOR :** simplifier la lecture des états.
- **Reprise :** `etape-23`.

#### Cycle 24 : décompter les drapeaux

- **RED :** tester que le nombre de drapeaux disponibles diminue lorsqu'un drapeau est posé.
- **GREEN :** gérer le décompte.
- **REFACTOR :** éviter les incohérences entre compteur et plateau.
- **Reprise :** `etape-24`.

#### Cycle 25 : restituer un drapeau

- **RED :** tester que le compteur augmente lorsqu'un drapeau est retiré.
- **GREEN :** gérer la restitution.
- **REFACTOR :** centraliser les règles de mise à jour.
- **Reprise :** `etape-25`.

#### Cycle 26 : ne pas dépasser le nombre de drapeaux

- **RED :** tester qu'il est impossible de poser un drapeau lorsque le compteur est à zéro.
- **GREEN :** refuser l'opération.
- **REFACTOR :** simplifier les contrôles de disponibilité.
- **Reprise :** `etape-26`.

#### Cycle 27 : ne pas révéler une cellule marquée

- **RED :** tester qu'une cellule marquée d'un drapeau ne peut pas être révélée.
- **GREEN :** faire respecter cette règle.
- **REFACTOR :** vérifier la cohérence des transitions d'état.
- **Reprise :** `etape-27`.

#### Cycle 28 : ne pas démarquer une cellule révélée

- **RED :** tester qu'une cellule révélée ne peut pas être démarquée.
- **GREEN :** refuser l'opération.
- **REFACTOR :** relire les transitions d'état, éliminer les duplications et exécuter tous les tests du moteur.
- **Reprise :** `etape-28`.

---

## 5. Chapitre 7 : construire les interfaces

Le moteur est désormais le cœur du programme. Il ne doit pas dépendre de Tkinter ni de l'affichage en terminal.

### Interface en terminal (TUI)

Si une interface textuelle est réalisée, elle doit permettre de configurer une partie, d'afficher la grille, de révéler une cellule, de gérer les drapeaux et de signaler la fin du jeu. Une bibliothèque telle que `colorama` peut faciliter l'affichage.

### Interface graphique Tkinter

Développer progressivement, en gardant les comportements du moteur testables séparément :

1. Créer la fenêtre et les contrôles de configuration.
2. Afficher la grille.
3. Gérer le clic gauche pour révéler une cellule.
4. Gérer le marquage et le retrait des drapeaux.
5. Actualiser toute la grille après une révélation en cascade.
6. Placer les mines lors du premier clic pour protéger la première cellule.
7. Afficher les conditions de victoire et de défaite.

Pour chaque interaction, identifier ce qui peut être testé sans interface graphique, puis ajouter des tests d'intégration adaptés. Les cycles détaillés de l'interface seront définis séparément.

## 6. Utiliser les points de reprise Git

Le dépôt pédagogique commence sur la branche `student`, au **point de départ** du projet. Les tags `etape-00` à `etape-28` désignent des états de référence en fin de cycle.

Pour commencer, suivez le README et développez vos propres tests et votre propre code. N'utilisez un point de reprise que si vous souhaitez repartir d'un état connu.

Pour voir les points de reprise disponibles :

```powershell
 git tag --list 'etape-*'
```

Pour repartir de l'état final du cycle 09 dans une **nouvelle branche** :

```powershell
 git switch --detach etape-09
 git switch -c reprise-etape-09
```

Vous pouvez alors reprendre le travail au cycle 10.

**Important :** changer de point de reprise ne fusionne pas votre travail avec la solution. Enregistrez ou sauvegardez vos modifications avant de changer de branche. Si vous avez déjà créé `reprise-etape-09`, choisissez un autre nom ou revenez sur cette branche.

Les tags donnent accès à des **solutions de référence**, pas à des réponses obligatoires : plusieurs implémentations peuvent satisfaire les mêmes tests.

## 7. Bilan

À la fin du parcours, vous devez être capable de :

- Transformer une exigence en test automatisé.
- Distinguer un échec RED attendu d'une erreur de test.
- Faire passer un test avec une implémentation minimale.
- Refactoriser sans régression.
- Tester les limites, les exceptions et les comportements aléatoires.
- Concevoir un moteur indépendant de ses interfaces.
- Utiliser Git pour enregistrer et reprendre votre progression.

**L'objectif n'est pas seulement de terminer un démineur : c'est d'apprendre à construire un logiciel, un comportement testé à la fois.**
