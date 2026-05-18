"""
Exercise 5: Putting It All Together
=====================================
Objective: Build a text-based battle turn simulator using variables,
conditionals, loops, and functions — all combined.

This is your first "mini program" — make it work end-to-end!

Run with: uv run python curriculum/module1-python-refresher/exercises/ex05_putting_together.py
"""

import random


# ------------------------------------------------------------------
# PART 1: Define your characters using variables
# ------------------------------------------------------------------

player_name = "Hero"
player_hp = 100
player_attack = 25

enemy_name = "Dark Slime"
enemy_hp = 60
enemy_attack = 15


# ------------------------------------------------------------------
# PART 2: Write your battle functions
# ------------------------------------------------------------------

def player_turn(enemy_hp, attack_power):
    """
    Simulate the player's attack.
    Returns the enemy's new HP after the attack.
    There's a 25% chance of a critical hit (double damage).
    """
    # TODO: use random.randint(1, 4) — if result == 4, it's a critical hit
    # TODO: calculate damage (double if crit)
    # TODO: print what happened: "Hero attacks for X damage!" (+ "CRITICAL!" if crit)
    # TODO: subtract damage from enemy_hp, return new enemy_hp
    return enemy_hp  # replace this with your logic


def enemy_turn(player_hp, attack_power):
    """
    Simulate the enemy's attack.
    Returns the player's new HP after the attack.
    """
    # TODO: similar to player_turn but for the enemy (no crits for the enemy)
    # TODO: print "Dark Slime attacks for X damage!"
    return player_hp  # replace this with your logic


# ------------------------------------------------------------------
# PART 3: The battle loop
# Keep fighting until one side reaches 0 HP.
# After each round, print both HP values.
# ------------------------------------------------------------------

print("=== BATTLE START ===")
print(f"{player_name} HP: {player_hp} | {enemy_name} HP: {enemy_hp}")
print()

round_num = 1

while player_hp > 0 and enemy_hp > 0:
    print(f"--- Round {round_num} ---")
    # TODO: call player_turn, update enemy_hp
    # TODO: check if enemy is defeated — break the loop if so
    # TODO: call enemy_turn, update player_hp
    # TODO: print current HP values
    round_num += 1
    break  # TODO: remove this break once your turns are implemented


# ------------------------------------------------------------------
# PART 4: Determine and print the winner
# ------------------------------------------------------------------

# TODO: after the loop, check who has HP remaining
# Print "Hero wins!" or "Dark Slime wins!"
# Also print how many rounds the battle lasted


# Challenge: Add a "run away" option — each round there's a 20% chance
# the player can escape. If they escape, the battle ends in a draw.
