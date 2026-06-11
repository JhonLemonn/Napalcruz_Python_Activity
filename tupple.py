import os

myTupple = ("Lemon", "Apple", "Banana", "Melon", "Cherry")


def  printTupple():
    count = 0
    for item in myTupple:
        print(f'{count}: {item}')
        count += 1


def printError(error):
    os.system('cls')
    print(error)
    input('press any to continue')