from .TournamentPlatform import TournamentPlatform
from .TournamentCard import TournamentCard


def main():
    print("=== DataDeck Tournament Platform ===\n")
    print("Registering Tournament Cards...\n")
    fire_drag = TournamentCard("Fire Dragon", 8, "epic", 1200,
                               "dragon_001", 50)
    shrek = TournamentCard("Shrek", 10, "Legendary", 1300, "shrek_007",
                           200)
    tournament = TournamentPlatform()
    res1 = tournament.register_card(shrek)
    res2 = tournament.register_card(fire_drag)
    print(f"{res1}\n"
          f"{res2}")
    print(f"{shrek.name} (ID: {shrek.card_id})")
    print("- Interfaces: [Card, Combatable, Rankable]")
    print(f"- Rating and record: {shrek.get_rank_info()}")
    print(f"\n{fire_drag.name} (ID: {fire_drag.card_id})")
    print("- Interfaces: [Card, Combatable, Rankable]")
    print(f"- Rating and record: {fire_drag.get_rank_info()}")
    print("\nCreating tournament match...")
    result = tournament.create_match("shrek_007", "dragon_001")
    print(f"Match result: {result}")
    leaderboard = tournament.get_leaderboard()
    print("Tournament Leaderboard:")
    print(f"{leaderboard}")
    print("\nPlatform Report:")
    report = tournament.generate_tournament_report()
    print(f"{report}")
    print("\n=== Tournament Platform Successfully Deployed! ===\n"
          "All abstract patterns working together harmoniously!")


main()
