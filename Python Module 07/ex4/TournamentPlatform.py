from .TournamentCard import TournamentCard
import random


class TournamentPlatform:
    def __init__(self):
        self.cards = {}
        self.winner = None
        self.loser = None
        self.match = 0

    def register_card(self, card: TournamentCard) -> str:
        self.cards[card.card_id] = card
        return f"{card.name} is registered for the match"

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        card1 = self.cards[card1_id]
        card2 = self.cards[card2_id]
        bracket = []
        bracket.append(card1)
        bracket.append(card2)
        if card1.power > card2.power:
            self.winner = card1
            self.loser = card2
        elif card1.power < card2.power:
            self.winner = card2
            self.loser = card1
        else:
            random.shuffle(bracket)
            self.winner = bracket[0]
            self.loser = bracket[1]
        self.winner.update_wins(1)
        self.loser.update_losses(1)
        match_result = {"winner": self.winner.card_id,
                        "loser": self.loser.card_id,
                        "winner_rating": self.winner.rating,
                        "loser_rating": self.loser.rating}
        self.match += 1
        return match_result

    def get_leaderboard(self) -> list:
        name_w = self.winner.name
        win_r = self.winner.get_rank_info()
        name_l = self.loser.name
        lose_r = self.loser.get_rank_info()
        leader_board = [(f"1. {name_w} {win_r}"),
                        f"2. {name_l} {lose_r}"]
        return leader_board

    def generate_tournament_report(self) -> dict:
        avg_rating = (self.winner.rating + self.loser.rating) / 2
        report = {"total_cards": len(self.cards),
                  "matches_played": self.match,
                  "avg_rating": avg_rating,
                  "platform_status": "active"}
        return report
