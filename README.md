# War Card Game

A Python implementation of the card game War, with a Monte Carlo analysis of thousands of simulated games.

## What it does
- Classes for `Card`, `Deck`, `Hand` and `Player`
- Full War rules, including wars (3 face-down cards) and nested wars
- A simulation that plays thousands of games and records the winner and game length

## How to run
    python3 main.py

The analysis notebook is `war_analysis.ipynb` (needs `matplotlib` and Jupyter).

## Findings (200,000 games)
- Average game length: about 173 rounds
- The distribution is right-skewed: most games last 100 to 150 rounds, with a long tail beyond 1000
- Player 1 wins about 50.7% of games, a small bias that is statistically significant. The cause is not yet identified.

## Ideas for later
- Find the source of the bias
- Count wars from the hand-size trace
