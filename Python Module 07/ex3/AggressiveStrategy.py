from .GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):
    def execute_turn(self, hand: list, battlefield: list) -> dict:
        mana_total = 0
        damage_dealt = 0
        battlefield = self.prioritize_targets(battlefield)
        cards_names = []
        for card in hand:
            mana_total += card.cost
            cards_names.append(card.name)
        damage_dealt = mana_total * 1.5
        actions = {"cards_played": cards_names, "mana_used": mana_total,
                   "targets_attacked": battlefield,
                   "damage_dealt": damage_dealt}
        return actions

    def get_strategy_name(self) -> str:
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: list) -> list:
        return available_targets
