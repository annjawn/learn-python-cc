"""
Exercise 3: OOP Basics — Classes and Objects
=============================================
Objective: Create a Player class with attributes and methods.

KEY INSIGHT: 'self' means "this specific object talking about itself."
When you write self.hp, you mean THIS player's hp — not every player's.

Mental model:
  class Player  ← the BLUEPRINT
  player1 = Player("Arjun", 100, 25)  ← an OBJECT built from the blueprint
  player2 = Player("Zara",  70,  55)  ← another object — totally separate

Run with: uv run python curriculum/module3-intermediate-python/exercises/ex03_oop_basics.py
"""


class Player:
    """A game player with name, hp, and attack power."""

    def __init__(self, name, hp, attack_power):
        """
        Called automatically when you do Player("Arjun", 100, 25).
        Sets up the player's starting attributes.
        """
        # TODO: store name, hp, and attack_power as self.attributes
        # self.name = name   ← like this
        pass

    def take_damage(self, damage):
        """Reduce this player's hp by damage amount."""
        # TODO: subtract damage from self.hp
        # Make sure hp doesn't go below 0
        pass

    def is_alive(self):
        """Returns True if this player still has hp > 0."""
        # TODO: return a boolean
        pass

    def display_stats(self):
        """Prints this player's current stats."""
        # TODO: print name, hp, and attack_power in a nice format
        # Example: "Arjun | HP: 100 | Attack: 25"
        pass

    def attack(self, other_player):
        """
        This player attacks another player.
        Deals self.attack_power damage to other_player.
        Prints what happened.
        """
        # TODO: call other_player.take_damage(self.attack_power)
        # TODO: print: "Arjun attacks Zara for 25 damage!"
        pass


# ------------------------------------------------------------------
# Test your class
# ------------------------------------------------------------------

# TODO: create two Player objects — a hero and an enemy
# hero = Player("Arjun", 100, 25)
# enemy = Player("Dark Slime", 60, 15)
hero = None   # TODO: replace None with Player("Arjun", 100, 25)
enemy = None  # TODO: replace None with Player("Dark Slime", 60, 15)

print("=== STARTING STATS ===")
# TODO: call display_stats() on both

print("\n=== BATTLE ===")
# TODO: hero attacks enemy
# TODO: enemy attacks hero
# TODO: print updated stats after each attack

print("\n=== STATUS CHECK ===")
# TODO: print whether each player is alive
# Use: "Arjun is alive: True"


# ------------------------------------------------------------------
# PART 2: Class with a class variable (shared across ALL objects)
# Track the total number of players ever created.
# ------------------------------------------------------------------

class TrackedPlayer(Player):
    total_created = 0  # class variable — shared by all instances

    def __init__(self, name, hp, attack_power):
        super().__init__(name, hp, attack_power)
        # TODO: increment TrackedPlayer.total_created by 1
        pass


p1 = TrackedPlayer("Arjun", 100, 25)
p2 = TrackedPlayer("Zara",  70,  55)
p3 = TrackedPlayer("Marcus", 90, 40)

print(f"\nTotal players created: {TrackedPlayer.total_created}")  # Should be 3


# Challenge: Add a heal(amount) method to Player that restores hp,
# but NEVER lets hp exceed a max_hp attribute you set in __init__.
