# Evil Wizard Battle

A simple terminal-based fantasy battle game written in Python.

You create a hero, choose actions each turn, and fight **The Dark Wizard** in a turn-based duel.

## Features

- Turn-based combat loop
- Four playable classes with unique abilities
- Randomized damage and healing values
- Enemy regeneration mechanic
- Health and stat tracking

## Character Classes

### Warrior
- **Base Stats:** 140 HP, 25 Attack
- **Power Slash:** High burst damage
- **Battle Cry:** Restores health

### Mage
- **Base Stats:** 100 HP, 35 Attack
- **Fireball:** Strong direct spell damage
- **Arcane Surge:** Deals damage and restores health based on damage dealt

### Archer
- **Base Stats:** 110 HP, 30 Attack
- **Quick Shot:** Two-hit attack for combined damage
- **Evade:** Avoids the next incoming attack

### Paladin
- **Base Stats:** 150 HP, 20 Attack
- **Holy Strike:** Heavy single attack
- **Divine Shield:** Blocks the next incoming attack

## Enemy

### Evil Wizard
- **Base Stats:** 150 HP, 15 Attack
- **Regenerate:** Heals for a small random amount at the start of its turn

## How To Run

1. Make sure Python 3 is installed.
2. From this folder, run:

```bash
python main_file.py
```

## Gameplay Actions

On your turn, choose one of the following:

- `1` Attack
- `2` Use Special Ability
- `3` Heal
- `4` View Stats

The battle ends when either your hero or the wizard reaches 0 health.
