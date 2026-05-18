"""
Exercise 4: Inheritance
========================
Objective: Build Warrior and Mage subclasses that inherit from Player.

Inheritance means: "A Warrior IS a Player, but with extra stuff."
The subclass gets ALL the parent class's methods for free.
It can also override them (replace them with its own version).

NOTE: Only start this exercise once ex03 is working!

Run with: uv run python curriculum/module3-intermediate-python/exercises/ex04_oop_inheritance.py
"""


class Player:
    """Base class — same as ex03. Do not change this."""

    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack_power = attack_power

    def take_damage(self, damage):
        self.hp = max(0, self.hp - damage)

    def is_alive(self):
        return self.hp > 0

    def display_stats(self):
        print(f"{self.name} | HP: {self.hp}/{self.max_hp} | Attack: {self.attack_power}")

    def special_ability(self):
        print(f"{self.name} has no special ability.")


# ------------------------------------------------------------------
# PART 1: Warrior subclass
# A Warrior has extra: armor (reduces incoming damage by a flat amount)
# and a special ability: "Shield Bash" (deals 2x damage once)
# ------------------------------------------------------------------

class Warrior(Player):
    """A tough fighter with armor and a powerful shield bash."""

    def __init__(self, name, hp, attack_power, armor):
        # TODO: call super().__init__(name, hp, attack_power)
        # TODO: also store self.armor and self.shield_bash_ready = True
        pass

    def take_damage(self, damage):
        """Override: armor reduces incoming damage."""
        # TODO: reduce damage by self.armor (minimum 0 damage total)
        # TODO: call the parent's take_damage with the reduced damage
        # TODO: print "Armor absorbed X damage!"
        pass

    def special_ability(self):
        """Shield Bash: deals 2x attack damage. Can only be used once."""
        # TODO: if shield_bash_ready:
        #   - print "SHIELD BASH! X deals N damage!"
        #   - return the damage amount (caller will apply it)
        #   - set shield_bash_ready to False
        # else: print "Shield Bash is on cooldown."
        pass


# ------------------------------------------------------------------
# PART 2: Mage subclass
# A Mage has mana, and a special ability: "Fireball" (costs 30 mana, deals 3x damage)
# ------------------------------------------------------------------

class Mage(Player):
    """A spellcaster with mana and powerful spells."""

    def __init__(self, name, hp, attack_power, mana):
        # TODO: call super().__init__()
        # TODO: store self.mana and self.max_mana = mana
        pass

    def display_stats(self):
        """Override: also show mana."""
        # TODO: call super().display_stats() first
        # TODO: then print the mana line
        pass

    def special_ability(self):
        """Fireball: costs 30 mana, deals 3x attack damage."""
        # TODO: if mana >= 30:
        #   - reduce mana by 30
        #   - deal = attack_power * 3
        #   - print "FIREBALL! X deals N damage!"
        #   - return deal
        # else: print "Not enough mana!" return 0
        pass


# ------------------------------------------------------------------
# PART 3: Test the battle
# ------------------------------------------------------------------

warrior = Warrior("Thor",   hp=150, attack_power=30, armor=8)
mage    = Mage("Merlin", hp=70,  attack_power=40, mana=100)

print("=== STARTING ===")
warrior.display_stats()
mage.display_stats()

print("\n=== ROUND 1: specials ===")
warrior_dmg = warrior.special_ability()
# TODO: apply warrior's damage to mage with mage.take_damage()

mage_dmg = mage.special_ability()
# TODO: apply mage's damage to warrior

print("\n=== AFTER ROUND 1 ===")
warrior.display_stats()
mage.display_stats()


# Challenge: Add a Healer subclass that has a heal_ally(ally) method
# that restores 40 hp to another Player object (capped at their max_hp).
