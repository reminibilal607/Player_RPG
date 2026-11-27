# 🌲 Forest Adventure

## Project Overview

Forest Adventure is a role-playing adventure game developed in Python using object-oriented programming and Pygame.

The player explores a mysterious forest, fights monsters, collects weapons and items, gains experience, and becomes stronger to defeat the final boss: the Dragon.

The project provides two playable interfaces: a console version and a graphical version.

## Features

- Interactive main menu
- 5×5 world map
- Random encounters
- Turn-based combat system
- Multiple monsters and a final boss
- Weapons and equipment management
- Inventory and consumable items
- Experience and level-up system
- JSON save and load system
- Graphical interface with Pygame
- Character and monster sprites
- Background music and sound effects
- Combat animations
- Smooth player movement
- Victory and defeat screens

## Technologies

- Python 3.14
- Pygame Community Edition
- Object-Oriented Programming (OOP)
- JSON
- Git and GitHub

## Installation

Install the required dependency:

`python -m pip install pygame-ce`

## How to Run

### Console Version

`python main.py`

### Graphical Version

`python main_gui.py`

## Game Controls

| Key | Action |
|---|---|
| Z | Move North |
| S | Move South |
| Q | Move West |
| D | Move East |
| E | Change equipped weapon |
| I | Open inventory |
| F5 | Save game |
| ESC | Return to main menu or close inventory |
| ENTER | Continue after combat |

Combat actions are performed using the graphical buttons.

## Game Objective

Explore the forest, defeat monsters, collect powerful weapons, manage your inventory, and improve your character's statistics.

The ultimate objective is to defeat the Dragon located at the bottom-right corner of the world map.

## Object-Oriented Programming

The project implements several fundamental OOP concepts:

- Classes and objects
- Inheritance
- Polymorphism
- Encapsulation
- Composition
- Modular architecture

## Testing

Run the RPG test suite:

`python -m tests.test_rpg`

Run the audio tests:

`python test_audio.py`

The project has been tested through automated tests, interactive tests, and a complete graphical playthrough.

## Educational Objectives

This project was developed to improve practical skills in Python programming, object-oriented design, game development, debugging, and software architecture.

## Author

Billal Remini

Prépa Mastère Digital — HETIC

Academic Year 2026–2027