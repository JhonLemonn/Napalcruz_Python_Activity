import os

mySet = set()

def addItem(item):
    mySet.add(item)
        
        
def removeItem(item):
    mySet.remove(item)    


def clearSet(confirmation):
    match confirmation:
        case 'Y':
            mySet.clear()
        case _:
            printError('Invalid Input')
    
        
def printSet():
    if len(mySet) == 0:
        print('Set is Empty')
    else:
        count = 0
        for item in mySet:
            print(f'{count}: {item}')
            count += 1


def printError(error):
    os.system('cls')
    print(error)
    input('press any to continue')