from ex0.Card import Card


class ArtifactCard(Card):
    def __init__(self, name: str, cost: int, rarity: str,
                 durability: int, effect: str):
        super().__init__(name, cost, rarity)
        self.durability = durability
        self.effect = effect

    def play(self, game_state: dict) -> dict:
        game_state = self.activate_ability()
        play = {"card_played": self.name,
                "mana_used": self.cost,
                "effect": game_state}
        return play

    def activate_ability(self) -> dict:
        ability = {"effect": self.effect,
                   "durability": self.durability}
        return ability
