from ex0.Card import Card


class SpellCard(Card):
    def __init__(self, name: str, cost: int, rarity: str, effect_type: str):
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type

    def play(self, game_state: dict) -> dict:
        effect = self.resolve_effect(game_state["effect"])
        play = {"card_played": self.name,
                "mana_used": self.cost,
                "effect": effect}
        return play

    def resolve_effect(self, targets: list) -> dict:
        effect = None
        if self.effect_type == "damage":
            effect = {"effect": f"Deal {len(targets)} damage to target"}
            return effect
        if self.effect_type == "heal":
            effect = {"effect": f"Healing {len(targets)} hp"}
            return effect
        if self.effect_type == "buff":
            effect = {"effect": "Buffing"}
            return effect
        if self.effect_type == "debuff":
            effect = {"effect": "Debuffing"}
        else:
            effect = {"effect": "No effect define"}
        return effect
