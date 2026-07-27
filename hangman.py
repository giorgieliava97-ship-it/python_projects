

from faker import Faker
import random

fake = Faker()

def display_hangman(tries):
    stages = [
        # 0 სიცოცხლე: ფინალური ეტაპი (სრული კაცი)
        r"""
           --------
           |      |
           |      O
           |     /|\
           |      |
           |     / \
           -
        """,
        # 1 სიცოცხლე: თავი, ტანი, ორივე ხელი და ერთი ფეხი
        r"""
           --------
           |      |
           |      O
           |     /|\
           |      |
           |     / 
           -
        """,
        # 2 სიცოცხლე: თავი, ტანი და ორივე ხელი
        r"""
           --------
           |      |
           |      O
           |     /|\
           |      |
           |      
           -
        """,
        # 3 სიცოცხლე: თავი, ტანი და ერთი ხელი
        r"""
           --------
           |      |
           |      O
           |     /|
           |      |
           |     
           -
        """,
        # 4 სიცოცხლე: თავი და ტანი
        r"""
           --------
           |      |
           |      O
           |      |
           |      |
           |     
           -
        """,
        # 5 სიცოცხლე: მხოლოდ თავი
        r"""
           --------
           |      |
           |      O
           |    
           |      
           |     
           -
        """,
        # 6 სიცოცხლე: საწყისი ცარიელი მდგომარეობა
        r"""
           --------
           |      |
           |      
           |    
           |      
           |     
           -
        """
    ]
    return stages[tries]


def get_random_word():
    
    while True:
        word = fake.word().upper()
        if len(word) >= 5 and word.isalpha():
            return word


def play_hangman():
    
    # words = ["PYTHON", "DEVELOPER", "VARIABLE", "FUNCTION", "ALGORITHM", "DJANGO", "ITERABLE"]
    # word = random.choice(words) 
    word = get_random_word()

    word_completion = "_" * len(word) 
    guessed = False
    guessed_letters = [] 
    tries = 6 

    print("Welcome to the Hangman!")
    print(display_hangman(tries))
    print(" ".join(word_completion))
    print("\n")


    while not guessed and tries > 0:
        guess = input("Please enter the letter: ").upper()

        
        if len(guess) == 1 and guess.isalpha():
            if guess in guessed_letters:
                print(f"You have already tried the letter '{guess}'")
            elif guess not in word:
                print(f"The letter '{guess}' isn't in the word.")
                tries -= 1
                guessed_letters.append(guess)
            else:
                print(f"Nice! The letter '{guess}' is in the word.")
                guessed_letters.append(guess)

                #ინდექსების პოვნა:
                word_as_list = list(word_completion)
                indices = [i for i, letter in enumerate(word) if letter == guess]
                for index in indices:
                    word_as_list[index] = guess
                
                word_completion = "".join(word_as_list) 
                
                if "_" not in word_completion:
                    guessed = True
        else:
            print("Wrong input! Please enter only 1 letter.")

        print(display_hangman(tries))
        print(" ".join(word_completion))
        print("\n")

    # შედეგის გამოცხადება
    if guessed:
        trophy = r"""
          (======)
           |    |
            \  /
             ||
           ======
        """
        print(trophy)
        print("Congratulations! You are the winner!")
    else:
        grave = r"""
            .-.
           |RIP|
           |___|
        """
        print(grave)
        print(f"Unfortunately you have lost. Secret word was: {word}")

if __name__ == "__main__":
    while True:
        play_hangman()  
        
        again = input("\nDo you want to play again? (y/n): ").lower()
        
        if again != 'y':
            print("Thanks for playing! Goodbye!")
            break  