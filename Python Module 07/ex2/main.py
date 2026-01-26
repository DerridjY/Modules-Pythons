from .EliteCard import EliteCard


def main():
    print("=== DataDeck Ability System ===\n")
    card = ["play", "get_card_info", "is_playable"]
    combatable = ["attack", "defend", "get_combat_stats"]
    magical = ["cast_spell", "channel_mana", "get_magic_stats"]
    print(f"EliteCard capabilities:\n\
- Card: {card}\n\
- Combatable: {combatable}\n\
- Magical: {magical}\n")
    arca_war = EliteCard("Arcane Warrior", 5, "Epic", 6, "melee", 4, 8, 4)
    print(f"Playing {arca_war.name} (Elite Card):\n")
    print("Combat phase:")
    attack = arca_war.attack("Goblin")
    print(f"Attack result: {attack}")
    defense = arca_war.defend(5)
    print(f"Defense result: {defense}")
    print("\nMagic phase:")
    targets = ["Gnome", "Oger"]
    spell_cast = arca_war.cast_spell("Ultra bomb", targets)
    print(f"Spell cast: {spell_cast}")
    mana_chan = arca_war.channel_mana(3)
    print(f"Mana channel: {mana_chan}")
    print("\nMultiple interface implementation successful!")


if __name__ == "__main__":
    main()
