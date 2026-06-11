import os

myDict = {}

def printDict():
    global myDict
    if len(myDict) == 0:
        print('Dictionary is Empty')
    else:
        for key , value  in myDict.items():
            print(f'{key}: {value}')       


def addItem(key,value):
    global myDict
    if key in myDict:
        printError(f'{key} is already in Dictionary with a value {value}')
    else:
        myDict[key] = value


def updateKey(searchKey, key):
    global myDict
    if searchKey in myDict:
        if key in myDict:
            printError(f'{key} is already in Dictionary')
        else:
            myDict[key] = myDict.pop(searchKey)
    else:
        printError(f'{searchKey} is not found in Dictionary')


def updateValue(searchKey, value):
    global myDict
    if searchKey in myDict:
        myDict[searchKey] = value
    else:
        printError(f'{searchKey} is not found in Dictionary')    
        

def removeItem(key):
    global myDict
    if key in myDict:
        myDict.pop(key)
    else:
        printError(f'{key} is not found in Dictionary')  


def printError(error):
    os.system('cls')
    print(error)
    input('press any to continue')