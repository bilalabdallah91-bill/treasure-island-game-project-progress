import time
import random
def welcome_message():
    print("="*70)
    print("☠️")
    print("\nWELCOME TO MY ISLAND\n")
    print("="*70)

#Begin the Game
#print("="*70)
def color_box():
    box = input(
        "you found three boxes:📦 a (black) and (white) and (green).\nwhich box do you want to open?").lower()
    if box =="black":
        print("\nyou open a box filled a snakes🐉🐉🐉!")
        time.sleep(1)
        print("Game over!")
    elif box == "white":
        print("\nyou open a box filed a spider🕸️🕸️🕸️")
        time.sleep(1)
        print("Game over!")
    elif box == "green":
        time.sleep(1)
        print("\nCongratulation! you found the treasure💰🏆🎆")
    else:
        print("invalid choice!❌")
def door_blue():

    print("oops! you open the crocodile door 🐊🐊🐊")
    time.sleep(1)
    print("Game Over!")

#####

count=random.randint(1,20)
while count>0:
    door = input(
    "there are two door in front of you:🚪 a (red) door and 🚪 a (blue) door\nwhich door do you want to open?").lower()
    time.sleep(1)
    if door == "red":
        print("\nGreat! you entred a room.")
        time.sleep(1)
        color_box()
    elif door == "blue":
        time.sleep(1)
        door_blue()
    else:
        print("invalid choice!❌")
    count-=1
    print("="*70)
print("Sorry!you finish your tried!")
    