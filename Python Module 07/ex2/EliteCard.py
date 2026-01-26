from ex0.Card import Card
from .Magical import Magical
from .Combatable import Combatable


class EliteCard(Card, Magical, Combatable):
    def __init__(self, name: str, cost: int, rarity: str, damage: int,
                 combat_type: str, armor: int, health: int, mana: int):
        super().__init__(name, cost, rarity)
        self.damage = damage
        self.combat_type = combat_type
        self.armor = armor
        self.health = health
        self.mana = mana

    def play(self, game_state: dict) -> dict:
        effect = game_state["health"]
        play = {"card_played": self.name,
                "mana_used": self.cost,
                "Hp left": effect}
        return play

    def attack(self, target) -> dict:
        attack = {"attacker": self.name, "target": target,
                  "damage": self.damage, "combat_type": self.combat_type}
        return attack

    def defend(self, incoming_damage: int) -> dict:
        def is_still_alive(incoming_damage: int):
            if incoming_damage > self.armor + self.health:
                return False
            else:
                return True

        defend = {"defender": self.name,
                  "damage_taken": incoming_damage - self.armor,
                  "damage_blocked": self.armor,
                  "still_alive": is_still_alive(incoming_damage)}
        return defend

    def get_combat_stats(self) -> dict:
        combats_stats = {"warrior": self.name,
                         "attack_damage": self.damage,
                         "combat_type": self.combat_type,
                         "health": self.health,
                         "armor": self.armor}
        return combats_stats

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        spell_cast = {"caster": self.name,
                      "spell_name": spell_name, "targets": targets,
                      "mana_used": self.cost}
        return spell_cast

    def channel_mana(self, amount: int) -> dict:
        mana_channel = {"channeled": amount, "total_mana": self.mana + amount}
        return mana_channel

    def get_magic_stats(self) -> dict:
        magic_stats = {"caster": self.name, "mana": self.mana}
        return magic_stats
