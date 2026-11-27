# Forest Adventure — Technical Documentation

## 1. Introduction

Forest Adventure is a role-playing game developed in Python using object-oriented programming. It provides both a console interface and a graphical interface developed with Pygame Community Edition.

The objective is to explore a forest, fight monsters, collect equipment, improve the player's statistics, and defeat the final boss.

## 2. Software Architecture

The project follows a modular architecture that separates game logic from graphical components.

| Module | Responsibility |
|---|---|
| characters/ | Character classes, player, monsters and boss |
| equipment/ | Weapons, potions and temporary bonuses |
| world/ | World map and movement management |
| game/ | Combat, encounters, menus and save system |
| gui/ | Graphical interfaces, animations and audio |
| assets/ | Images, music and sound effects |
| tests/ | Functional and interactive tests |
| docs/ | Project documentation |
| main.py | Console application entry point |
| main_gui.py | Graphical application entry point |

This architecture improves maintainability, readability and code reusability.

## 3. Object-Oriented Programming

The project uses several object-oriented programming principles.

### 3.1 Inheritance

The Character class defines common attributes and methods shared by the player and monsters.

The boss class inherits from the monster class, which inherits from Character.

### 3.2 Polymorphism

Different item classes implement their own use() method:

- Potion restores health.
- Attack Boost temporarily increases attack.
- Defense Boost temporarily increases defense.

### 3.3 Aggregation

The player maintains collections of weapons and consumable items.

### 3.4 Method Overriding

The player overrides the attack_target() method to include the damage provided by the equipped weapon.

## 4. World Map

The world is represented by a two-dimensional list containing five rows and five columns.

Each cell represents a location:

- S: Starting position.
- F: Forest.
- B: Final boss.
- P: Current player position when displayed.

The player starts at coordinates (0, 0), while the Dragon is located at coordinates (4, 4).

Before each movement, the game checks whether the destination is within the map boundaries.

## 5. Combat System

The combat system follows a turn-based approach.

During each turn, the player can:

- Attack the enemy.
- Use an item.
- Escape from combat.

If the enemy remains alive after an attack or item use, it performs a counterattack.

### 5.1 Player Damage Calculation

Damage = max(1, Attack + Weapon Damage − Enemy Defense)

For example:

- Player attack: 20
- Weapon damage: 5
- Enemy defense: 5
- Final damage: 20

### 5.2 Enemy Damage Calculation

Damage = max(1, Enemy Attack − Player Defense)

The minimum damage is one point, preventing attacks from becoming completely ineffective.

Health points cannot decrease below zero.

## 6. Experience and Level System

The player receives experience points after defeating an enemy.

The experience required to reach the next level is calculated as:

Required XP = 100 × Current Level

Each level-up provides:

- Maximum health: +20
- Attack: +5
- Defense: +3
- Full health restoration

Remaining experience points are preserved after leveling up.

The system also supports multiple level-ups from a single experience reward.

## 7. Weapons and Inventory

The player starts with a Knife and can discover stronger weapons during exploration.

| Weapon | Damage |
|---|---:|
| Knife | 5 |
| Sword | 15 |
| Axe | 25 |
| Legendary Sword | 40 |

Consumable items are stored in the player's inventory and removed after successful use.

Health restoration is limited by the player's maximum health.

Temporary combat bonuses are removed when combat ends.

## 8. Random Encounters

The encounter system uses Python's random module to generate unpredictable events during exploration.

Possible events include:

- Monster encounters.
- Weapon discoveries.
- Item discoveries.
- Safe exploration without an encounter.

Random events make each playthrough different and encourage exploration.

## 9. Save and Load System

The game uses JSON serialization to store the player's progress in save.json.

Saved information includes:

- Character name.
- Current and maximum health.
- Attack and defense.
- Level and experience.
- Inventory.
- Available weapons.
- Equipped weapon.
- Current map position.

During loading, the game reconstructs the corresponding Python objects using the saved information.

The system handles missing or invalid save files.

## 10. Graphical User Interface

The graphical interface is implemented using Pygame.

It contains several application states:

- Main menu.
- Exploration.
- Combat.
- Inventory.
- Victory.
- Defeat.

The main event loop manages keyboard inputs, mouse interactions, screen rendering and state transitions.

The graphical application targets 60 frames per second.

## 11. Animation System

Animations are managed using time-based calculations rather than blocking delays.

### 11.1 Player Movement

Linear interpolation is used to calculate intermediate positions between two map cells.

Position = Start + Progress × (Destination − Start)

The movement duration is 200 milliseconds.

Additional movement commands are temporarily blocked during the transition.

### 11.2 Combat Animations

The combat interface includes:

- Player attack animations.
- Enemy attack animations.
- Damage flashes.
- Floating damage indicators.
- Progressive health bar transitions.
- Level-up visual effects.

Combat inputs are restricted during active attack animations.

## 12. Audio System

The AudioManager class centralizes music and sound effect management.

Background music:

- Main menu music.
- Forest music.
- Combat music.
- Boss music.

Sound effects:

- Attack.
- Damage.
- Potion.
- Level-up.
- Victory.
- Defeat.
- Button click.
- Save game.

Music and sound effect volumes can be managed independently.

## 13. Error Handling

The application includes mechanisms to handle common errors:

- Invalid movements.
- Invalid inventory selections.
- Missing image files.
- Missing audio files.
- Missing save files.
- Corrupted JSON data.

These mechanisms improve application stability.

## 14. Testing

The project includes automatic and interactive tests covering character creation, combat, equipment, inventory, experience, movement and random encounters.

The graphical interface has also been tested manually, including animations, audio, saving, loading and a complete playthrough.

## 15. Future Improvements

Possible future improvements include:

- Larger maps.
- Multiple levels and environments.
- Additional monsters and bosses.
- Character customization.
- Difficulty selection.
- Settings menu.
- Additional quests.
- Improved artificial intelligence for enemies.

## 16. Conclusion

Forest Adventure demonstrates the practical application of Python programming, object-oriented programming, modular software architecture, graphical interface development, animation, audio management and data serialization.

The project combines mathematical calculations, algorithmic logic and interactive game development.

**Author:** Billal Remini

**Institution:** HETIC

**Program:** Prépa Mastère Digital

**Academic Year:** 2026–2027