from app.db import SessionLocal
from app.models.player import Player
from app.models.game import Game
# Randomly choose a character for the dragon
import random

CHARACTERS = {
    "wizard": {"hp": 70, "damage": 150},
    "elf": {"hp": 100, "damage": 100},
    "human": {"hp": 150, "damage": 20},
    "dwarf": {"hp": 80, "damage": 50},
}
# Dragon Stats (as integers)
# Dragon
DRAGON_HP = 300
DRAGON_DAMAGE = 50
DRAGON_TYPES = ["Dragon Warrior", "Dragon Mage", "Dragon Knight"]


def create_or_get_player(username, nickname):
    session = SessionLocal()
    player = session.query(Player).filter_by(u_name=username).first()
    if not player:
        player = Player(u_name=username, nick_name=nickname)
        session.add(player)
        session.commit()
        session.refresh(player)
        print(f"✅ New player created: {player.u_name}")
    return player


def save_game(player_id, character, dragon, won):
    session = SessionLocal()
    game = Game(
        player_id=player_id,
        character=character,
        dragon_type=dragon,
        won=won
    )
    session.add(game)
    session.commit()
    print(f" Game saved: {character} vs {dragon}, Won={won}")


def play_game():
    username = input("Enter your username: ")
    nickname = input("Enter your nickname: ")
    player = create_or_get_player(username, nickname)

    while True:
        dragon_hp = DRAGON_HP
        dragon_character = random.choice(DRAGON_TYPES)
        print(f"\n A wild {dragon_character} appears! (HP={dragon_hp}, Damage={DRAGON_DAMAGE})")

        # Pick character
        while True:
            print("\nChoose Your Character:")
            for i, char in enumerate(CHARACTERS.keys(), 1):
                print(f"{i}. {char.capitalize()}")
            choice = input("Pick a character or type 'exit': ").lower()

            if choice == "exit":
                print("Thanks for playing! Goodbye.")
                return

            if choice in CHARACTERS or choice in ["1", "2", "3", "4"]:
                if choice.isdigit():
                    choice = list(CHARACTERS.keys())[int(choice)-1]
                character = choice
                my_hp = CHARACTERS[character]["hp"]
                my_damage = CHARACTERS[character]["damage"]
                break
            else:
                print("Invalid choice, try again.")

        print(f"\nYou chose {character.capitalize()}! (HP={my_hp}, Damage={my_damage})")

        # Battle loop
        while True:
            dragon_hp -= my_damage
            print(f"The {character} hit the Dragon! Dragon HP = {dragon_hp}")
            if dragon_hp <= 0:
                print("The Dragon has been defeated!")
                save_game(player.id, character, dragon_character, True)
                break

            my_hp -= DRAGON_DAMAGE
            print(f"The Dragon strikes back! {character} HP = {my_hp}")
            if my_hp <= 0:
                print(f"The {character} has fallen!")
                save_game(player.id, character, dragon_character, False)
                break

        again = input("\nPlay again? (yes/no): ").lower()
        if again != "yes":
            print("Thanks for playing! Goodbye.")
            break


if __name__ == "__main__":
    play_game()