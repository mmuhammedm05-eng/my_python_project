import random
import time
import os

def cleen_screen():
    os.system('cls' if os.name=='nt' else 'clear')
#عمل كلمات عشوائية واختيارها
words=['bord','chair','school','food','bus','jacket']
random_word=random.choice(words)

letters=[]
#وضع شرطة لكل حرف في الكلمة
symbol="_"
def create_symbols():
    for letter in random_word:
      letters.append(symbol)
create_symbols()

#الاشكال
HANGMANPICS = ['''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''','''
  +---+
  |   |
      |
      |
      |
      |
=========''']
        
duplicate_letters=[]

attempts=7
print(random_word) # هذا السطر سيزال بعد الانتهاء من كتابة البرنامج
#دالة اللعبة
def the_game():
    print("""𝄞WeLcOmE𝄞 To the HANGMANN game.""")
    time.sleep(2)
    print("In fornt of you there is a random word you need to guess correctly, or the man will die 🥺")
    time.sleep(2)
    print(HANGMANPICS[6])
    input("Are you ready?🔮")
    cleen_screen()
    time.sleep(2)
    global attempts
    print(HANGMANPICS[6])
    print(' '.join(letters))
    while attempts>0 and symbol in letters:
        user_choice=input('Enter your Guess:')
        if user_choice in random_word :
            if user_choice in duplicate_letters:
                print("This letter gussed.Try again!")
                continue
            for i in range(len(random_word)):  
                if random_word[i]==user_choice:
                    letters[i]=user_choice 
                    print(' '.join(letters))
                    duplicate_letters.append(user_choice)
                   
        else:
            if user_choice in duplicate_letters:
                print("This letter gussed.Try again!")
                continue
            print("Wrong guess! 😔")
            attempts-=1
            print(HANGMANPICS[attempts])
            print(f"You have {attempts} more lives.🥶")
            duplicate_letters.append(user_choice)

if attempts==0:
    print("Game over! You havn't more lives.😥❌❗")

else:
    print("YOU WiN !🎯🎉🏆 ")
        

#تم انجاز مشكلة تكرار الاحرف بقي فقط مشكلة الفصل بين الاحرف المتكررة 
        


the_game()

