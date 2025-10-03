#Creating a Menu using a while loop
#Tom Tomlinson

#Create a function that will display the menu, this can be called at anytime
def gameMenu(): #define the game menu function to output options
    print("[1] Play the game")
    print("[2] Instructions")
    print("[3] High Score")
    print("[0] Quit the game")
    
def instructions(): #define the instructions funtion to output instructions
    print("Press R to roll the dice, if you get a double you win, if you do not get a double, press R to roll again.")

def game(): #define the game function to output the game
    import random #this is a module that allows us to generate a random number
    exitGame="R" #set exitGame flag so that the player will roll the dice
    while(exitGame!="Q"): #as long as the input is not Q for quit the dice keep rolling
    
        #roll dice1 and get a random value between 1 and 6
        exitGame=input("Enter 'R' to roll the die, Q to Quit")
        if(exitGame=='Q'): #check if choice is Q to quit the game this will break from the while loop and quit the game
            break
        randomDice1 = random.randint(1, 6) #here we use the randint function imported from the random module
        print("Dice1: you rolled a ", randomDice1,"\n")
        #Now roll dice2
        randomDice2 = random.randint(1, 6)
        print("Dice2: you rolled a ", randomDice2)
        
        if (randomDice1==randomDice2):
            print("Lucky you had a double", randomDice1)
        else:
            print("Bad luck, try again")
    
    print("Game over")

#initial call the function game menu
gameMenu()
choice=int(input("Enter choice "))
#Using the while conditional statement, Note: each choice could be used to call another function
while choice!=0:
    if choice==1:
        print("play the game")
        game()
    elif choice==2:
        print("Game Instructions")
        instructions()
    elif choice==3:
        print("High Score")
    else:
        print("invalid option")
    #Ask for choices again otherwise the while loop will never exist
    gameMenu()
    choice=int(input("Enter choice"))
    
print("Hope you enjoyed the game. Bye")