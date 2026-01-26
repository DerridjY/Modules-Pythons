from .Deck import Deck
from .SpellCard import SpellCard
from .ArtifactCard import ArtifactCard
from ex0.CreatureCard import CreatureCard


def main():
    print("=== DataDeck Deck Builder ===\n")
    print("Building deck with different card types...")
    deck = Deck()
    lightining = SpellCard("Lightning Bolt", 3, "rare", "damage")
    mana_crist = ArtifactCard("Mana Crystal", 2, "common",
                              "Permanent", "+1 mana per turn")
    fire_drag = CreatureCard("Fire Dragon", 5, "Legendary", 4, 10)
    deck.add_card(lightining)
    deck.add_card(mana_crist)
    deck.add_card(fire_drag)
    deck.shuffle()
    deck_stats = deck.get_deck_stats()
    card = deck.draw_card()
    card1 = deck.draw_card()
    card2 = deck.draw_card()

    def print_play(card):
        if isinstance(card, CreatureCard):
            effect = {"state": "Creature summoned to battlefield"}
            print(f"Play result: {card.play(effect)}")
        elif isinstance(card, ArtifactCard):
            effect = {"effect": card.activate_ability()}
            print(f"Play result: {card.play(effect)}")
        elif isinstance(card, SpellCard):
            targets = [card1, card2]
            print(f"Play result: {card.play(card.resolve_effect(targets))}")

    print(f"Deck stats: {deck_stats}")
    print("Drawing and playing cards:\n")
    print(f"Drew: {card.name}", type(card))
    print_play(card)
    print(f"\nDrew: {card1.name}", type(card1))
    print_play(card1)
    print(f"\nDrew: {card2.name}", type(card2))
    print_play(card2)
    print("\nPolymorphism in action: Same interface, \
different card behaviors!")


if __name__ == "__main__":
    main()
