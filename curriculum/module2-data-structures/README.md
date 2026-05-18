# Module 2: Data Structures

**Weeks 3–5** | 5 exercises + 1 mini project + 3 HTML visualizations

## What This Module Covers

Lists, dictionaries, and tuples are how programs hold *collections* of data. Before this module you could store one player. After it, you can store 1000 players, their inventories, and their stats — all organized and easy to access.

**Open the visualizations in your browser BEFORE starting each exercise. They make everything click.**

## Exercises

| File | What You'll Build |
|------|-------------------|
| `ex01_lists.py` | A game inventory — add/remove/display items |
| `ex02_dictionaries.py` | A player stats dict — name, hp, attack with update functions |
| `ex03_tuples.py` | A coordinate system for game positions |
| `ex04_nested_structures.py` | A team roster — list of player-dicts |
| `ex05_comprehensions.py` | Filter and transform lists in one line |

## Mini Project

**`inventory_manager.py`** — A full RPG inventory system:
- Player has a backpack (list of item dictionaries)
- Each item has: name, type, weight
- Functions: add_item, remove_item, total_weight, items_by_type, display_inventory

## Visualizations

Open these in your browser **before** starting the corresponding exercise:

| File | Open Before |
|------|-------------|
| `visuals/list_visual.html` | ex01 |
| `visuals/dict_visual.html` | ex02 |
| `visuals/nested_visual.html` | ex04 |

## Skills You'll Have After This Module

- Create, access, and modify lists
- Use list methods: append, pop, remove, sort, len
- Create and access dictionaries by key
- Use dict methods: keys(), values(), items(), get()
- Understand why tuples are different from lists
- Navigate nested data (list of dicts)
- Write list comprehensions

## How to Run

```bash
uv run python curriculum/module2-data-structures/exercises/ex01_lists.py
```
