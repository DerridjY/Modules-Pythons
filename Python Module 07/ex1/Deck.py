from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from .ArtifactCard import ArtifactCard
from .SpellCard import SpellCard
import random


class Deck:
    def __init__(self):
        self.deck = []
        self.spells = 0
        self.artifact = 0
        self.creature = 0
        self.cost_tot = 0

    def add_card(self, card: Card) -> None:
        self.deck.append(card)

    def remove_card(self, card_name: str) -> bool:
        for card in self.deck:
            if card.name == card_name:
                self.deck.remove(card)
                return True
        else:
            return False

    def shuffle(self) -> None:
        random.shuffle(self.deck)

    def draw_card(self) -> Card:
        if len(self.deck) > 0:
            Card = self.deck.pop(0)
            return Card
        else:
            return None

    def get_deck_stats(self) -> dict:
        avg_cost = 0
        creature = 0
        artifact = 0
        spells = 0
        cost_tot = 0
        if len(self.deck) > 0:
            for card in self.deck:
                if isinstance(card, CreatureCard):
                    creature += 1
                if isinstance(card, ArtifactCard):
                    artifact += 1
                if isinstance(card, SpellCard):
                    spells += 1
                cost_tot += card.cost
        if len(self.deck) > 0:
            avg_cost = cost_tot / len(self.deck)
        deck_info = {"total_cards": (len(self.deck)),
                     "creatures": creature,
                     "spells": spells,
                     "artifacts": artifact,
                     "avg_cost": round(avg_cost, 1)}
        return deck_info
