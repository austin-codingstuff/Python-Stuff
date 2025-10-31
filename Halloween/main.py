"""
Happy Halloween Monster Selector - Main Program

"""

from playsound import playsound
import time
from monsters import Vampire, Zombie, Witch, Ghost


def play_sound(monster_type):
    """Plays a sound effect depending on the monster."""
    sound_files = {
        'vampire': 'sounds/vampire.mp3',
        'zombie': 'sounds/zombie.mp3',
        'witch': 'sounds/witch.mp3',
        'ghost': 'sounds/ghost.mp3'
    }
    try:
        playsound(sound_files[monster_type])
    except Exception:
        print(f"(Warning: Missing or error playing {sound_files[monster_type]} — sound skipped.)")


def main():
    """Main function."""
    print("*** Welcome to the Haunted Monster Selector! ***")
    print("Choose your monster:")
    print("1. Vampire")
    print("2. Zombie")
    print("3. Witch")
    print("4. Ghost")

    choice = input("\nEnter the number of your choice: ")

    if choice == '1':
        monster = Vampire()
        print("\n*** You have summoned a Vampire! ***")
        play_sound('vampire')
    elif choice == '2':
        monster = Zombie()
        print("\n*** You have awakened a Zombie! ***")
        play_sound('zombie')
    elif choice == '3':
        monster = Witch()
        print("\n*** You have called upon a Witch! ***")
        play_sound('witch')
    elif choice == '4':
        monster = Ghost()
        print("\n*** You have disturbed a Ghost! ***")
        play_sound('ghost')
    else:
        print("\n*** That's not a valid monster... The darkness grows uneasy. ***")
        return

    time.sleep(1)
    monster.print_info()
    print("\n*** Beware... it watches you from the shadows! ***")


if __name__ == "__main__":
    main()