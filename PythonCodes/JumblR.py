import random

listOfWords = ["destitute", "dismantle", "extinction", "fathom", "franchise", "gibberish", "haughty", "insane",
               "juncture", "genesis", "kudos", "lunatic", "luminary",
               "mandarin", "mundane", "narcissist", "nullify", "oblivion", "odour", "regard",
               "enormity", "lieutenant", "advocate", "charisma", "analytically",
               "establishment", "insignificance", "scanty", "damn", "carrot", "tomato", "chair", "table", "television"]

easyList = []
mediumList = []
difficultList = []


def printBox(parameter_string):
    print("\u001b[33m", end="")
    print("-" * ((len(parameter_string)) + 8))
    print("|", end="")
    print(" " * 3, end="")
    print("\u001b[0m", end="")
    print(parameter_string, end="")
    print("\u001b[33m", end="")
    print(" " * 3, end="")
    print("|")
    print("-" * ((len(parameter_string)) + 8))
    print("\u001b[0m", end="")


def printSuccess(parameter_string):
    print("\u001b[32m", end="")
    print("-" * ((len(parameter_string)) + 8))
    print("|", end="")
    print(" " * 3, end="")
    print("\u001b[0m", end="")
    print(parameter_string, end="")
    print("\u001b[32m", end="")
    print(" " * 3, end="")
    print("|")
    print("-" * ((len(parameter_string)) + 8))
    print("\u001b[0m", end="")


def printGuess(parameter_string):
    print("\u001b[36m", end="")
    print("-" * ((len(parameter_string)) + 8))
    print("|", end="")
    print(" " * 3, end="")
    print("\u001b[0m", end="")
    print(parameter_string, end="")
    print("\u001b[36m", end="")
    print(" " * 3, end="")
    print("|")
    print("-" * ((len(parameter_string)) + 8))
    print("\u001b[0m", end="")


def printError(parameter_string):
    print("\u001b[31m", end="")
    print("-" * ((len(parameter_string)) + 8))
    print("|", end="")
    print(" " * 3, end="")
    print("\u001b[0m", end="")
    print(parameter_string, end="")
    print("\u001b[31m", end="")
    print(" " * 3, end="")
    print("|")
    print("-" * ((len(parameter_string)) + 8))
    print("\u001b[0m", end="")


def gamePy(listParameter):
    printBox("Play the Game (1):")
    printBox("     Exit (0):    ")
    print("\u001b[32m", end="")
    validator = input(":> ")
    print("\u001b[0m", end="")
    while validator != '1' and validator != '0':
        printError("Invalid Input! Enter 0 or 1")
        print("\u001b[32m", end="")
        validator = input()
        print("\u001b[0m", end="")
    if validator == 0:
        printError("Bye")
        exit()
    while True:
        jumbledWord = str(listParameter[random.randint(0, len(listOfWords) - 1)])
        correctWord = jumbledWord
        list1 = list(jumbledWord)
        for loop in range(20):
            a = random.randint(0, len(jumbledWord) - 1)
            c = list1[a]
            b = random.randint(0, len(jumbledWord) - 1)
            list1[a] = list1[b]
            list1[b] = c
        result = ''.join(str(item) for item in list1)
        statement = "The jumbled word is '" + result + "' :"
        printBox(statement)
        printGuess("Your Guess?")
        print(":> ", end="")
        inputAnswer = input()
        while inputAnswer != correctWord:
            printError("Wrong! Try again:")
            inputAnswer = input(":> ")
        printSuccess("Yes! You got the answer right!")
        printBox("Do you want to play again or exit? (1 for play again, 0 for exit)")
        validator = input(":> ")
        while validator != '0' and validator != '1':
            printError("Invalid Value, Enter 0 or 1.")
            print("\u001b[32m", end="")
            validator = input(":> ")
            print("\u001b[0m", end="")
        if validator == '0':
            printError("Bye")
            exit(0)


printSuccess("Welcome to the Word-Guessing Game!Where you will be given a jumbled up word and you have to correct it!")
printGuess("Choose your difficulty level:")
printBox("1.Easy | 2.Medium | 3.Hard | 0.Exit")
difficulty = input(":> ")
while difficulty != '1' and difficulty != '3' and difficulty != '2' and difficulty != '0':
    printError("Invalid Input! Please enter correct value")
    difficulty = input(":> ")
if difficulty == '1':
    gamePy(easyList)
elif difficulty == '2':
    gamePy(mediumList)
elif difficulty == '3':
    gamePy(difficultList)
elif difficulty == '0':
    exit()
