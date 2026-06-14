import os
import list
import set
import tupple
import dict


while True:
    os.system('cls')
    print('-----ACTIVITY-----')
    print()
    print('[A] List')
    print('[B] Set')
    print('[C] Tuple')
    print('[D] Dictionary')
    print('[E] Exit')
    choice = input('-> ').capitalize()

    match choice:
        case 'A':
            while True:
                os.system('cls')
                print('-----LIST-----')
                list.printList()
                print() 
                print('[A] Add')
                print('[B] Insert')
                print('[C] Remove')
                print('[D] Exit')
                choice = input('-> ').capitalize()

                match choice:
                    case 'A':
                        os.system('cls')
                        print('-----ADD-----')
                        itemNew = input("Item name: ").capitalize()

                        if itemNew in list.myList:
                            list.printError(f'{itemNew} is already in list')
                        else:
                            list.addItem(itemNew)

                    case 'B':
                        try:
                            os.system('cls')
                            print('-----INSERT-----')
                            list.printList()
                            print()
                            
                            itemInsert = input('Name: ').capitalize()
                            indexInsert = int(input('Location: '))
                            
                            if itemInsert in list.myList:
                                list.printError(f'{itemInsert} is already in list')
                            else:
                                list.insertItem(indexInsert, itemInsert)
                        except:
                            list.printError('Invalid Input')
                    
                    case 'C':
                        os.system('cls')
                        print('-----DELETE-----')
                        list.printList()
                        print()
                        itemRemove = input("Item name: ").capitalize()

                        if itemRemove in list.myList:
                            list.removeItem(itemRemove)

                        else:
                           list.printError(f'{itemRemove} is not found in the list')

                    case 'D':
                        break

                    case _:
                        list.printError('Invalid Input')

        case 'B': 
            while True:
                os.system('cls')
                print('-----SET-----')
                set.printSet()
                print()
                print('[A] Add')
                print('[B] Remove')
                print('[C] Clear')
                print('[D] Exit')
                choice = input('-> ').capitalize()
                
                match choice:
                    case 'A':
                        os.system('cls')
                        print('-----ADD ITEM-----')
                        itemNew = input('Item name: ').capitalize()
                        
                        if itemNew in set.mySet:
                            set.printError('Item is already in Set')
                        else:
                            set.addItem(itemNew)
                    
                    case 'B':
                        os.system('cls')
                        print('-----REMOVE ITEM-----')
                        set.printSet()
                        print()
                        itemRemove = input('Item name: ').capitalize()
                        
                        if itemRemove in set.mySet:
                            set.removeItem(itemRemove)
                        else:
                            set.printError(f'{itemRemove} is not found in Set')
                    
                    case 'C':
                        os.system('cls')
                        print('-----CLEAR SET-----')
                        confirmClear = input('Confirm to clear [Y]: ').capitalize()
                        
                        if len(set.mySet) == 0:
                            set.printError('Set is Empty')
                        else:
                            set.clearSet(confirmClear)
                    
                    case 'D':
                        break
                    
                    case _:
                        set.printError('Invalid Input')

        case 'C':
            while True:
                os.system('cls')
                print('-----TUPLE-----')
                tupple.printTupple()
                print()
                print('[A] Exit')
                print()
                choice = input('-> ').capitalize()
                
                match choice:
                    case 'A':
                        break
                    case _:
                        tupple.printError('Invalid Input')

        case 'D':
            while True:
                os.system('cls')
                print('-----DICTIONARY-----')
                dict.printDict()
                print()
                  
                print('[A] Add')
                print('[B] Edit')
                print('[C] Remove')
                print('[D] Exit')
                choice = input('-> ').capitalize()
                
                match choice:
                    case 'A':
                       os.system('cls')
                       print('-----ADD KEY-----')
                       print()
                       
                       key= input('Key name: ').capitalize()
                       value = input('value: ').capitalize()
                       
                       dict.addItem(key, value) 
                    case 'B':
                        while True:
                            os.system('cls')
                            print('-----EDIT KEY AND VALUE-----')
                            dict.printDict()
                            print()
                            
                            print('[A] Edit Key')
                            print('[B] Edit Value')
                            print('[C] Exit')
                            choice = input('-> ').capitalize()
                            
                            match choice:
                                case 'A':
                                    os.system('cls')
                                    print('-----UPDATE KEY-----')
                                    dict.printDict()
                                    
                                    print()
                                    SearchKey = input('Key to update: ').capitalize()
                                    newKey = input('Update key: ').capitalize()
                                    
                                    dict.updateKey(SearchKey, newKey)
                                case 'B':
                                    os.system('cls')
                                    print('-----UPDATE VALUE-----')
                                    dict.printDict()
                                    
                                    print()
                                    searchKey = input('Key: ').capitalize()
                                    newValue = input('Update Value: ').capitalize()
                                    
                                    dict.updateValue(searchKey, newValue)
                                case 'C':
                                    break
                                case _:
                                    dict.printError('Invalid input')
                            
                    case 'C':
                        os.system('cls')
                        print('-----REMOVE-----')
                        dict.printDict()
                        print()
                        
                        removeKey = input('Key name: ').capitalize()
                        dict.removeItem(removeKey)
                    case 'D':
                        break
                    case _:
                        dict.printError('Invalid Input')
    
        case 'E':
            os.system('cls')
            print('Program Terminated')
            break
        
        case _:
            list.printError('Invalid Input')                   
                         