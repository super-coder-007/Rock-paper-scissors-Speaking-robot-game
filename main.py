import random
import pyttsx3

'''
1 = rock
2 = paper
3 = scissors
'''
def game():
    print("""Rock Paper Scissors!
        Press 'r' to choose Rock
        Press 's' to choose Scissors
        Press 'p' to choose Paper""")
    computer = random.choice([1, 2, 3])
    yourchoice = input("What do you choose? ")
    youDict = {"r": 1, "p": 2, "s": 3}
    reverseDict = {1: "Rock", 2: "Paper", 3: "Scissors"}

    you = youDict[yourchoice]

    print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

    if(computer == you):
        print("It's a Draw!")
        engine=pyttsx3.init()
        engine.say("It's a Draw!")
        engine.runAndWait()
    else:       
        if(computer==1 and you==2):   #c-y = -1
            print("You Win!")
            engine=pyttsx3.init()
            engine.say("Congrats! You Won!")
            engine.runAndWait()
        elif(computer==1 and you==3):  #c-y = -2
            print("You Lost!")
            engine=pyttsx3.init()
            engine.say("You Lost!")
            engine.runAndWait()          
        elif(computer==2 and you==1):  #c-y = 1
            print("You Lost!")
            engine=pyttsx3.init()
            engine.say("You Lost!")
            engine.runAndWait()  
        elif(computer==2 and you==3):  #c-y = -1
            print("You Win!")
            engine=pyttsx3.init()
            engine.say("Congrats! You Won!")
            engine.runAndWait()
        elif(computer==3 and you==1):  #c-y = 2
            print("You Win!")
            engine=pyttsx3.init()
            engine.say("Congrats! You Won!")
            engine.runAndWait()
        elif(computer==3 and you==2):  #c-y = 1
            print("You Win!")
            engine=pyttsx3.init()
            engine.say("Congrats! You Won!")
            engine.runAndWait()

    print("Play Again!")
    engine=pyttsx3.init()
    engine.say("Play Again!")
    engine.runAndWait()


