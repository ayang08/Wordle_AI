import random
from colorama import Fore, Back, Style, init
init(autoreset=True) #Ends color formatting after each print statement
import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.join(current_dir, '..')
sys.path.append(parent_dir)

try:
    from WordleAI import WordleAI as WordleAI
except ModuleNotFoundError:
    print("WordleAI.py is not found.")
    
from wordle_secret_words import get_secret_words
from valid_wordle_guesses import get_valid_wordle_guesses

class Wordle:
    def __init__(self):
        self.valid_secret_words = get_secret_words()
        self.valid_wordle_guesses = get_valid_wordle_guesses()
        self.AI = WordleAI(self.valid_wordle_guesses, self.valid_secret_words)
        self.reset_game()
    
    def reset_game(self):
        self.secret_word = random.choice(list((self.valid_secret_words)))
        self.guesses = []
        self.guess_feedbacks = []
    
    def get_guess(self):
        while True:
            guess = input("Enter your guess (or type H for a hint): ").strip().upper()
            if guess in self.valid_wordle_guesses or guess.lower() == 'h':
                return guess
            else:
                print("Invalid guess")

    def play_round(self):
        print('WORDLE START')
        print('Secret word is decided.')
        end_of_game = False
        while not end_of_game:
            player_guess = self.get_guess()
            if player_guess.lower() == 'h':
                hint = self.AI.guess(self.guesses, self.guess_feedbacks)
                print(f'\nTry {hint}\n')
            else:
                self.guesses.append(player_guess)
                feedback = self.AI.get_feedback(player_guess, self.secret_word)
                self.guess_feedbacks.append(feedback)
                print(self)
                if player_guess == self.secret_word:
                    print('You guessed the word!')
                    end_of_game = True
                elif len(self.guess_feedbacks) >= 6:
                    print('Out of guesses!')
                    end_of_game = True
    
    def __str__(self):
        print_str = ''
        for i in range(len(self.guesses)):
            guess = self.guesses[i]
            feedback = self.guess_feedbacks[i]
            for j in range(len(guess)):
                char = feedback[j]
                guess_char = guess[j]
                if char.isupper():
                    print_str += Style.BRIGHT + Fore.BLACK + Back.GREEN + char.upper() + Style.RESET_ALL
                elif char.islower():
                    print_str += Style.BRIGHT + Fore.BLACK + Back.YELLOW + char.upper() + Style.RESET_ALL
                else:
                    print_str += Style.DIM + Fore.BLACK + Back.WHITE + guess_char.upper() + Style.RESET_ALL
            print_str += '\n'
        return print_str

if __name__ == "__main__":
    game = Wordle()
    choice = input('Play game? (Y/N) ').upper()
    while choice == 'Y':
        game.play_round()
        choice = input('Play game? (Y/N)').upper()
        if choice == 'Y':
            game.reset_game()