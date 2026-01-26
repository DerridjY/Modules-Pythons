from ex0.Card import Card
from ex2.Combatable import Combatable
from .Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):
    def __init__(self, name: str, cost: int, rarity: str, rating: int,
                 card_id: str, power: int):
        super().__init__(name, cost, rarity)
        self.rating = rating
        self.card_id = card_id
        self.wins = 0
        self.losses = 0
        self.power = power

    def play(self, game_state: dict) -> dict:
        play = {"card_id": self.card_id,
                "mana_used": self.cost,
                "Rating": self.rating}
        return play

    def attack(self, target) -> dict:
        attack = {"attacker": self.name, "target": target}
        return attack

    def defend(self, incoming_damage: int) -> dict:
        defend = {"defender": self.name,
                  "damage_taken": incoming_damage}
        return defend

    def get_combat_stats(self) -> dict:
        calc = {"wins": self.wins, "losses": self.losses}
        return calc

    def calculate_rating(self) -> int:
        return self.rating

    def get_tournament_stats(self) -> dict:
        tourn_stats = {"card_id": self.card_id,
                       "rating": self.rating,
                       "wins": self.wins,
                       "losses": self.losses}
        return tourn_stats

    def update_wins(self, wins: int) -> None:
        self.wins += wins
        self.rating += 16 * wins

    def update_losses(self, losses: int) -> None:
        self.losses += losses
        self.rating -= 16 * losses

    def get_rank_info(self) -> dict:
        rank_info = {"Rating": self.rating,
                     "Record": f"{self.wins}-{self.losses}"}
        return rank_info
