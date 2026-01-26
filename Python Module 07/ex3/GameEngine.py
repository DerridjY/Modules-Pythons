from .CardFactory import CardFactory
from .GameStrategy import GameStrategy


class GameEngine:
    def __init__(self):
        self.turns = 0
        self.damage_tot = 0

    def configure_engine(self, factory: CardFactory,
                         strategy: GameStrategy) -> None:
        self.factory = factory
        self.strategy = strategy
        self.deck = self.factory.create_themed_deck(1)

    def simulate_turn(self) -> dict:
        hand = (self.deck["creatures"] + self.deck["spells"]
                + self.deck["artifacts"])
        self.names = []
        for card in hand:
            self.names.append(card.name)
        targets = ["Player", "Lutin malicieux"]
        res = self.strategy.prioritize_targets(targets)
        self.turn_act = self.strategy.execute_turn(hand, res)
        self.turns += 1
        return self.turn_act

    def get_engine_status(self) -> dict:
        total_cards = (len(self.deck["creatures"]) +
                       len(self.deck["spells"]) + len(self.deck["artifacts"]))
        damage = self.turn_act["damage_dealt"]
        self.damage_tot += damage
        report = {"turns_simulated": self.turns,
                  "strategy_used": self.strategy.get_strategy_name(),
                  "total_damage": self.damage_tot,
                  "cards_created": total_cards}
        return report
