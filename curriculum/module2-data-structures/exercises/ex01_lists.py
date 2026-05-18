"""
Exercise 1: Lists
=================
Objective: Build a game inventory using a Python list.
Master: creation, indexing, slicing, and list methods.

BEFORE STARTING: open visuals/list_visual.html in your browser!

Run with: uv run python curriculum/module2-data-structures/exercises/ex01_lists.py
"""

# ------------------------------------------------------------------
# PART 1: Create and access
# ------------------------------------------------------------------

inventory = ["Sword", "Shield", "Health Potion", "Map", "Torch"]

# TODO: print the first item in the inventory
print("First item:", inventory[0])  # TODO: change index to get the LAST item too

# TODO: print the last item using a negative index
# hint: inventory[-1]

# TODO: print the middle 3 items using slicing
# hint: inventory[1:4]


# ------------------------------------------------------------------
# PART 2: Modify the inventory
# ------------------------------------------------------------------

inventory.append("Magic Ring")   # TODO: understand what append does
# TODO: remove "Map" from the inventory using inventory.remove("Map")
# TODO: print the updated inventory and its length with len()


# ------------------------------------------------------------------
# PART 3: Searching and checking
# ------------------------------------------------------------------

# TODO: check if "Shield" is in the inventory (use 'in') and print the result
# hint: print("Shield" in inventory)

# TODO: find the index of "Torch" in the inventory
# hint: inventory.index("Torch")

# TODO: count how many "Health Potion" items are in the inventory
# hint: inventory.count("Health Potion")


# ------------------------------------------------------------------
# PART 4: Sorting and reversing
# ------------------------------------------------------------------

# TODO: print the inventory sorted alphabetically (don't change the original)
# Hint: look up sorted() — it returns a NEW list without changing the original
# vs .sort() which changes the list in place

# TODO: print the inventory in reverse order


# ------------------------------------------------------------------
# PART 5: Loop through the inventory
# ------------------------------------------------------------------

print("\n=== INVENTORY ===")
# TODO: loop through inventory and print each item with its position number
# Output should look like:
#   1. Sword
#   2. Shield
#   etc.
# Hint: use enumerate(inventory) to get both the index and the item


# Challenge: The inventory has a max size of 5 slots.
# Write a function add_to_inventory(inventory, item) that:
#   - Adds the item IF there's space
#   - Prints "Inventory full!" if not
