from .FantasyCardFactory import FantasyCardFactory
from .AggressiveStrategy import AggressiveStrategy
from .GameEngine import GameEngine


def main():
    print("=== DataDeck Game Engine ===\n")
    print("Configuring Fantasy Card Game...")
    print("Factory: FantasyCardFactory\n"
          "Strategy: AggressiveStrategy")
    fantasy_card = FantasyCardFactory()
    aggr_strategy = AggressiveStrategy()
    game_engine = GameEngine()
    available = fantasy_card.get_supported_types()
    print(f"Available types: {available}")
    fantasy_card.create_creature("L'ane")
    fantasy_card.create_creature("Shrek")
    fantasy_card.create_creature("Goblin")
    fantasy_card.create_spell("Lightning Bolt")
    fantasy_card.create_spell("Super Sayan")
    fantasy_card.create_artifact("Book of Ytennah")
    game_engine.configure_engine(fantasy_card, aggr_strategy)
    turn1 = game_engine.simulate_turn()
    hand = game_engine.names
    print("\nSimulating aggressive turn...")
    print(f"Hand: {hand}")
    print("\nTurn execution:")
    print(f"Strategy: {aggr_strategy.get_strategy_name()}")
    print(f"Actions: {turn1}")
    print("\nGame report")
    report = game_engine.get_engine_status()
    print(f"Game Report: {report}")
    print("\nAbstract Factory + Strategy Pattern: \
Maximum flexibility achieved!")


main()
