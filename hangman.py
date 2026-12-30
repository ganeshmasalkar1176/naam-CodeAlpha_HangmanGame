"""Hangman Game - CodeAlpha Internship, Task 1."""
import random

WORDS = ["python", "laptop", "college", "network", "database"]
HINTS = [
    "A popular programming language",
    "A portable computer",
    "A place for higher studies",
    "Connected computers",
    "An organised collection of data",
]
MAX_WRONG = 6


def show_status(word, guessed, wrong):
    """Print the hidden word, guessed letters and remaining chances."""
    display = [letter if letter in guessed else "_" for letter in word]
    print("\nWord:", " ".join(display))
    print("Guessed letters:", ", ".join(guessed) or "none")
    print("Chances left:", MAX_WRONG - wrong)


def get_guess(guessed):
    """Return a new letter (a-z) or the word 'hint'."""
    while True:
        guess = input("Guess a letter (or type hint): ").strip().lower()
        if guess == "hint":
            return guess
        elif len(guess) != 1 or not ("a" <= guess <= "z"):
            print("Please enter a single letter from a to z.")
        elif guess in guessed:
            print("You already guessed that letter.")
        else:
            return guess


def play_game():
    """Play one round and return the points earned."""
    index = random.randrange(len(WORDS))
    word = WORDS[index]
    guessed = []
    wrong = 0
    hint_used = False

    while wrong < MAX_WRONG:
        show_status(word, guessed, wrong)
        guess = get_guess(guessed)

        if guess == "hint":
            print("Hint:", HINTS[index])
            hint_used = True
            continue

        guessed.append(guess)
        if guess in word:
            print("Correct!")
            if all(letter in guessed for letter in word):
                points = (MAX_WRONG - wrong) * 10
                if hint_used:
                    points = points // 2
                print(f"\nYou won! The word was '{word}'. Points: {points}")
                return points
        else:
            wrong += 1
            print("Wrong guess!")

    print(f"\nGame over! The word was '{word}'.")
    return 0


def main():
    print("=== Welcome to Hangman ===")
    score = 0
    wins = 0
    rounds = 0
    while True:
        points = play_game()
        rounds += 1
        score += points
        if points > 0:
            wins += 1
        print(f"Score: {score} | Wins: {wins}/{rounds}")
        if input("\nPlay again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
