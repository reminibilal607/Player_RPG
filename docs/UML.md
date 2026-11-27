# Forest Adventure — UML Class Diagram

## 1. Characters and Equipment

```mermaid
classDiagram
    class Character {
        +name
        +hp
        +max_hp
        +attack
        +defense
        +level
        +display_stats()
        +attack_target(target)
        +is_alive()
    }

    class player {
        +xp
        +xp_required
        +inventory
        +weapons
        +equipped_weapon
        +add_item(item)
        +use_item(index)
        +show_inventory()
        +add_weapon(weapon)
        +equip_weapon(index)
        +gain_xp(amount)
        +level_up()
        +attack_target(target)
    }

    class monster {
        +xp_reward
    }

    class boss

    class weapon {
        +name
        +damage
        +display_stats()
    }

    class item {
        +name
        +value
        +display_stats()
    }

    class potion {
        +use(player)
    }

    class attack_boost {
        +use(player)
    }

    class defense_boost {
        +use(player)
    }

    Character <|-- player
    Character <|-- monster
    monster <|-- boss

    item <|-- potion
    item <|-- attack_boost
    item <|-- defense_boost

    player "1" o-- "*" weapon
    player "1" o-- "*" item
```

## 2. World and Game Architecture

```mermaid
classDiagram
    class Map {
        +rows
        +cols
        +grid
        +player_row
        +player_col
        +move(direction)
        +display_map()
        +choose_direction()
    }

    class Encounter {
        +check_encounter()
        +generate_monster()
        +generate_weapon()
        +generate_item()
    }

    class MainGUI {
        <<module>>
        +create_new_game()
        +load_image()
    }

    class MainMenu {
        +draw()
        +handle_event(event)
    }

    class HUD {
        +draw(hero)
    }

    class CombatView {
        +hero
        +enemy
        +attack()
        +enemy_turn()
        +use_item(index)
        +finish(result)
        +draw()
        +handle_event(event)
    }

    class InventoryView {
        +draw()
        +handle_event(event)
    }

    class VictoryView {
        +draw()
        +handle_event(event)
    }

    class DefeatView {
        +draw()
        +handle_event(event)
    }

    class AudioManager {
        +sounds
        +current_music
        +music_volume
        +sound_volume
        +play_music(name)
        +play_sound(name)
        +stop_music()
        +stop_all()
    }

    MainGUI --> Map
    MainGUI --> Encounter
    MainGUI --> MainMenu
    MainGUI --> HUD
    MainGUI --> CombatView
    MainGUI --> InventoryView
    MainGUI --> VictoryView
    MainGUI --> DefeatView
    MainGUI --> AudioManager
    CombatView --> AudioManager
```

## 3. Object-Oriented Programming Concepts

- Inheritance
- Multiple-level inheritance
- Polymorphism
- Method overriding
- Aggregation
- Abstraction
- Modular architecture

## Author

Billal Remini

HETIC — Prépa Mastère Digital

2026–2027
