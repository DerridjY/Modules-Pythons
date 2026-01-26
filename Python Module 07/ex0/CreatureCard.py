from .Card import Card


class CreatureCard(Card):
    def __init__(self, name: str, cost: int,
                 rarity: str, attack: int, health: int):
        super().__init__(name, cost, rarity)
        self.attack = attack
        self.health = health
        self.type = "Creature"

    def get_card_info(self) -> dict:
        card_info = super().get_card_info()
        extra_info = {"type": self.type,
                      "attack": self.attack,
                      "health": self.health}
        card_info.update(extra_info)
        return card_info

    def play(self, game_state: dict) -> dict:
        effect = game_state["state"]
        play = {"card_played": self.name,
                "mana_used": self.cost,
                "effect": effect}
        return play

    def attack_target(self, target) -> dict:
        attack = {"attacker": self.name,
                  "target": target,
                  "damage_dealt": self.attack,
                  "combat_resolved": True}
        return attack
