# Gold & Secrets Adventure

A lightweight, text-based adventure game built with Python where you embark on a journey to find gold, manage your health, and trade mysterious secrets.

## Features
- **Custom Character & Difficulty:** Name your hero and choose a difficulty level that scales how much gold and health you gain or lose per action.
- **Resource Management:** Balance your starting **100 Gold** and **100 Health** as you make choices.
- **Secret Trading System:** Buy and sell secrets for **15 Gold** each with strangers—keep track of everything you know at the end of every turn.
- **Zero External Dependencies:** Runs using pure Python with no extra libraries needed.

## Gameplay Options
At each turn, choose one of the following commands:
- **`talk`** — Spend gold and health to interact with strangers, then choose to **`buy`** or **`sell`** secrets (15 gold each).
- **`explore`** — Earn gold based on your difficulty level at the cost of some health.
- **`rest`** — Recover health based on your difficulty level.
- **`quit`** — End your journey and exit the game.

## Requirements
- Python 3.6 or higher (uses f-strings).

## How to Run
1. Clone this repository:
```bash
git clone https://github.com/rajtiramkumarpravin-debug/gold-and-secrets-python.git
```
2. Navigate into the folder:
```bash
cd gold-and-secrets-python
```

3. Run the game:
```bash
python main.py
```

