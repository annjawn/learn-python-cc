"""
Mini Project: RPG Inventory Manager
======================================
Build a complete inventory system for an RPG game.

The player has a backpack. Each item in the backpack is a dictionary:
  {"name": "Sword", "type": "weapon", "weight": 5.0}

Your system needs to support:
  - Adding items (with a weight limit)
  - Removing items by name
  - Displaying all items
  - Filtering items by type
  - Calculating total weight

This is YOUR design — the function signatures are given, you fill them in.

Run with: uv run python curriculum/module2-data-structures/projects/inventory_manager.py
"""

MAX_WEIGHT = 20.0  # The backpack can't hold more than this


def create_item(name, item_type, weight):
    """Creates and returns an item dictionary."""
    # TODO: build and return a dict with "name", "type", "weight"
    pass


def add_item(backpack, item):
    """
    Adds item to backpack if total weight allows.
    Prints why if it can't be added.
    Returns the updated backpack.
    """
    # TODO: calculate current total weight
    # TODO: check if adding item would exceed MAX_WEIGHT
    # TODO: if okay, append and print "Added: [item name]"
    # TODO: if not, print "Can't add [name] — too heavy! ([current]/[max] kg)"
    # TODO: return the backpack
    pass


def remove_item(backpack, item_name):
    """
    Removes the item with the given name from backpack.
    Prints "Item not found" if it doesn't exist.
    Returns the updated backpack.
    """
    # TODO: search for the item by name
    # TODO: remove it if found, print "Removed: [name]"
    # TODO: print "Item not found: [name]" if not found
    pass


def display_inventory(backpack):
    """Prints all items in the backpack with their stats."""
    # TODO: print a header
    # TODO: if backpack is empty: print "Your backpack is empty."
    # TODO: otherwise, print each item: "1. Sword (weapon) — 5.0 kg"
    # TODO: print total weight at the bottom: "Total: 12.5 / 20.0 kg"
    pass


def total_weight(backpack):
    """Returns the total weight of all items in the backpack."""
    # TODO: sum up all the "weight" values
    # Hint: a comprehension is perfect here
    pass


def items_by_type(backpack, item_type):
    """Returns a list of items that match the given type."""
    # TODO: filter the backpack by item_type
    pass


# ------------------------------------------------------------------
# DEMO — run this to test your functions
# ------------------------------------------------------------------

backpack = []

sword    = create_item("Iron Sword",     "weapon",  5.0)
shield   = create_item("Wooden Shield",  "armor",   8.0)
potion   = create_item("Health Potion",  "consumable", 0.5)
boots    = create_item("Leather Boots",  "armor",   2.0)
bow      = create_item("Longbow",        "weapon",  4.0)
big_rock = create_item("Giant Boulder",  "misc",    25.0)  # Too heavy!

backpack = add_item(backpack, sword)
backpack = add_item(backpack, shield)
backpack = add_item(backpack, potion)
backpack = add_item(backpack, boots)
backpack = add_item(backpack, bow)
backpack = add_item(backpack, big_rock)  # Should fail

print()
display_inventory(backpack)

backpack = remove_item(backpack, "Wooden Shield")
backpack = remove_item(backpack, "Dragon Egg")  # Doesn't exist

print()
display_inventory(backpack)

print("\nWeapons:", [item["name"] for item in items_by_type(backpack, "weapon")])
