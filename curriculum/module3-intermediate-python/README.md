# Module 3: Intermediate Python

**Weeks 6–8** | 5 exercises + 1 mini project

## What This Module Covers

File I/O, classes, and error handling. Classes are the big one — every game engine, every game, every serious Python program uses them. You'll learn to think in **blueprints and objects**.

## Exercises

| File | What You'll Build |
|------|-------------------|
| `ex01_file_reading.py` | Read and parse a "high scores" text file |
| `ex02_file_writing.py` | Save a new high score back to the file |
| `ex03_oop_basics.py` | A `Player` class with attributes and methods |
| `ex04_oop_inheritance.py` | `Warrior` and `Mage` subclasses of `Player` |
| `ex05_error_handling.py` | Wrap file I/O and user input in try/except |

## Mini Project

**`student_gradebook.py`** — A `Gradebook` class that:
- Stores student names and scores in a dict
- Adds and updates grades
- Computes class average
- Saves grades to a file
- Loads grades from a file
- Handles file-not-found gracefully

## Skills You'll Have After This Module

- Read and write text files using `with open()`
- Define classes with `__init__` and `self`
- Create objects from a class
- Use inheritance to build specialized classes
- Handle errors with `try`/`except`/`finally`

## The OOP Mental Model

Think of a **class** as a blueprint for a house.
Think of an **object** as an actual house built from that blueprint.

Two houses can have the same layout but different colors and addresses.
Two Player objects can have the same methods but different names and HP.

## How to Run

```bash
uv run python curriculum/module3-intermediate-python/exercises/ex03_oop_basics.py
```
