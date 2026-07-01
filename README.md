# Repository Scoring System

Repository Scoring System est un outil Python permettant d'évaluer automatiquement la **criticité des fichiers d'un dépôt Git** à partir de plusieurs métriques techniques.

## Fonctionnalités

Le système analyse chaque fichier et calcule un score de criticité (0 à 100) en utilisant :

- Dépendances entrantes
- Dépendances sortantes
- Complexité cyclomatique
- Fréquence des modifications (Git)
- Nombre de contributeurs
- Présence de tests
- Dette technique
- Contenu sensible

## Installation

```bash
git clone https://github.com/arkanide1/repository-scoring-system.git
cd repository-scoring-system
```

## Utilisation

Exécuter le programme en indiquant le chemin du dépôt à analyser :

```bash
python scorer.py chemin/vers/le/repository
```

## Résultat

Le programme :

- extrait les métriques de chaque fichier ;
- calcule un score de criticité sur 100 ;
- classe les fichiers du plus critique au moins critique ;
- génère un fichier `results/criticality_scores.csv`.

## Technologies

- Python 3
- AST
- Git
- pathlib
- subprocess
