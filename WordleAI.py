import sys
import os
import random

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.join(current_dir, '..')
sys.path.append(parent_dir)

from wordle_secret_words import get_secret_words
from valid_wordle_guesses import get_valid_wordle_guesses

class WordleAI:
    def __init__(self, all_valid_words: list[str], valid_wordle_answers: list[str]):
        self.valid_guesses = all_valid_words
        self.possible_answers = valid_wordle_answers
        # Add additional data attributes as needed
        pass

    def get_feedback(self, guess: str, secret_word: str) -> str:
        '''Generates a feedback string based on comparing a 5-letter guess with the secret word. 
            The feedback string uses the following schema: 
                - Correct letter, correct spot: uppercase letter ('A'-'Z')
                - Correct letter, wrong spot: lowercase letter ('a'-'z')
                - Letter not in the word: '-'

            Args:
                guess (str): The guessed word
                secret_word (str): The secret word

            Returns:
                str: Feedback string, based on comparing guess with the secret word
            
            Examples
            >>> AI = WordleAI(get_valid_wordle_guesses(), get_secret_words()) 
            >>> AI.get_feedback("lever", "EATEN") == "-e-E-"
            True
            >>> AI.get_feedback("LEVER", "LOWER") == "L--ER"
            True
            >>> AI.get_feedback("MOMMY", "MADAM") == "M-m--"
            True
            >>> AI.get_feedback("ARGUE", "MOTTO") == "-----"
            True
            >>> AI.get_feedback("PIECE", "SLATE") == "----E"
            True
            >>> AI.get_feedback("TROUT", "FRUIT") == "-R-uT"
            True
        '''

        guess = guess.upper()
        secret_word = secret_word.upper()
        
        ans = ['-'] * 5
        letter_count = {}
        
        for char in secret_word:
            letter_count[char] = letter_count.get(char, 0) + 1
            
        for i in range(5):
            if guess[i] == secret_word[i]:
                ans[i] = guess[i]
                letter_count[guess[i]] -= 1
                
        for i in range(5):
            if ans[i] == '-': 
                if guess[i] in letter_count and letter_count[guess[i]] > 0:
                    ans[i] = guess[i].lower()
                    letter_count[guess[i]] -= 1
                    
        return "".join(ans)
        
        '''
        TWO LOOPS OPTION

        guess = guess.lower()
        secret_word = list(secret_word.lower())
        
        result = ['-'] * len(guess)

        for i in range(len(guess)):
            guess_char = guess[i]
            secret_word_char = secret_word[i]
            if guess_char == secret_word_char:
                result[i] = guess_char.upper()
                secret_word[i] = None

        for i in range(len(guess)):
            guess_char = guess[i]
            result_char = result[i]
            if guess_char in secret_word: 
                secret_word_char_ind = secret_word.index(guess_char)
                if result_char == '-' and secret_word_char_ind != -1 and secret_word_char_ind != i:
                    result[i] = guess_char.lower()
                    secret_word[secret_word_char_ind] = None

        return ''.join(result)
        '''

    def guess(self, guesses: list[str], feedback: list[str]) -> str:
        '''Analyzes feedback from previous guesses/feedback (if any) to make a new guess
        
        Args:
            guesses (list): A list of string guesses, which could be empty
            feedback (list): A list of feedback strings, which could be empty
            
        Returns:
            str: a valid guess that is exactly 5 uppercase letters
        '''
        if not guesses:
            #return random.choice(['SLATE', 'TRACE', 'CRANE', 'TARES'])
            return "SALET"
        
        for word in self.possible_answers:
            valid_guess = True
            for i in range(len(guesses)):
                simulated_feedback = self.get_feedback(guesses[i], word)
                if simulated_feedback != feedback[i]:
                    valid_guess = False
                    break
            if valid_guess == True:
                return word.upper()
            
        return 'HELLO'
            
                

if __name__ == "__main__":
    AI = WordleAI(get_valid_wordle_guesses(), get_secret_words())
    print(AI.get_feedback("LEVER", "LOWER")) #"L--ER"
    print(AI.get_feedback("least", "hello")) #"lE---"
    print(AI.get_feedback("hello", "least")) #"-El--"
    print(AI.get_feedback("crane", "poser")) #"-r--e"
    print(AI.get_feedback("llama", "hello")) #"ll---"
    print(AI.get_feedback("llama", "least")) #"L-A--"
    print(AI.get_feedback("guess", "chant")) #"-----"
    print(AI.get_feedback("guess", "guess")) #"GUESS"
    print(AI.get_feedback("least", "steal")) #"least"
    print(AI.get_feedback("tired", "tried")) #"TirED"
    print(AI.get_feedback("lever", "eaten")) #"-e-E-"
    guesses = ["CRANE", "CATER"]
    feedback = ["crA-e", "cater"]
    print(AI.guess(guesses, feedback)) #REACT
