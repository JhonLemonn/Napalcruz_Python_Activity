import os

myList = []

def addItem(item):
     myList.append(item)


def insertItem(index, item):
    if index > len(myList):
        printError('Invalid index')
    else:
        myList.insert(index, item)


def removeItem(item):
    myList.remove(item)
    
    
def printList():
    if len(myList) == 0:
        print("List is Empty")
    else:
        count = 0
        for item in myList:
            print(f'{count}: {item}')
            count += 1


def printError(error):
    os.system('cls')
    print(error)
    input('press any to continue')