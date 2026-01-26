from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard
from .CardFactory import CardFactory
import random


class FantasyCardFactory(CardFactory):
    def __init__(self):
        self.creatures = []
        self.spells = []
        self.artifacts = []

    def create_creature(self, name_or_power) -> Card:
        if name_or_power == "Fire dragon":
            creature = CreatureCard("Fire dragon", 8, "Epic", 10, 10)
            self.creatures.append(creature)
        elif name_or_power == "Goblin":
            creature = CreatureCard("Goblin", 3, "common", 2, 3)
            self.creatures.append(creature)
        elif name_or_power == "Shrek":
            creature = CreatureCard("Shrek", 20, "Legendary", 60, 200)
            self.creatures.append(creature)
        elif name_or_power == "L'ane":
            creature = CreatureCard("L'ane", 10, "Legendary", 30, 100)
            self.creatures.append(creature)
        else:
            creature = None
        return creature

    def create_spell(self, name_or_power) -> Card:
        if name_or_power == "Lightning Bolt":
            spell = SpellCard("Lightning Bolt", 3, "common", "damage")
            self.spells.append(spell)
        elif name_or_power == "Vent putride":
            spell = SpellCard("Vent putride", 6, "rare", "debuff")
            self.spells.append(spell)
        elif name_or_power == "Super Sayan":
            spell = SpellCard("Super Sayan", 10, "Legendary", "buff")
            self.spells.append(spell)
        elif name_or_power == "Currative touch":
            spell = SpellCard("Currative touch", 8, "Epic", "heal")
            self.spells.append(spell)
        else:
            spell = None
        return spell

    def create_artifact(self, name_or_power) -> Card:
        if name_or_power == "Crystal Mana":
            artifact = ArtifactCard("Crystal Mana", 2, "common",
                                    "Permanent", "+1 mana per turn")
            self.artifacts.append(artifact)
        elif name_or_power == "Sword of Hell":
            artifact = ArtifactCard("Sword of Hell", 6, "Legendary",
                                    "Permanent", "Unleash the fury of hell")
            self.artifacts.append(artifact)
        elif name_or_power == "Hearth of stone":
            artifact = ArtifactCard("Hearth of stone", 4, "Epic",
                                    "1 hour", "Petrify your enemy")
            self.artifacts.append(artifact)
        elif name_or_power == "Book of Ytennah":
            artifact = ArtifactCard("Book of Ytennah", 10, "Legendary",
                                    "Permanent", "+10 in knowledge and "
                                    "+3 knife resistance")
            self.artifacts.append(artifact)
        else:
            artifact = None
        return artifact

    def create_themed_deck(self, size: int) -> dict:
        def shuffle(attribute: list) -> list:
            random.shuffle(attribute)
            return attribute

        shuffle(self.creatures)
        shuffle(self.artifacts)
        shuffle(self.spells)
        if size > len(self.creatures):
            deck_creatures = []
        else:
            deck_creatures = self.creatures[:size]
        if size > len(self.spells):
            deck_spells = []
        else:
            deck_spells = self.spells[:size]
        if size > len(self.artifacts):
            deck_artifacts = []
        else:
            deck_artifacts = self.artifacts[:size]
        deck = {"creatures": deck_creatures,
                "spells": deck_spells,
                "artifacts": deck_artifacts}
        return deck

    def get_supported_types(self) -> dict:
        creatures = ["Fire dragon", "Goblin", "Shrek", "L'ane"]
        spells = ["Lightning Bolt", "Vent putride", "Super Sayan",
                  "Currative touch"]
        artifacts = ["Crystal Mana", "Sword of Hell", "Hearth of stone",
                     "Book of Ytennah"]
        available = {"creatures": creatures, "spells": spells,
                     "artifacts": artifacts}
        return available
