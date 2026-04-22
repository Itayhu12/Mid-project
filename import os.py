import os
import random
import datetime

file_path = r"c:\Users\Admin\visualstudio\DevSecOps\Projectmid\treasure.txt"
file_save = r"c:\Users\Admin\visualstudio\DevSecOps\Projectmid\scores.txt"
string_treasue="Treasure"

def init():
   
    # Delete if exists
    if os.path.exists(file_path):
        os.remove(file_path)
        print(f"Deleted existing file: {file_path}")

    # Create new empty file
    with open(file_path, 'w') as f:
        pass

    print(f"Created new file: {file_path}")
    print(f"File exists: {os.path.exists(file_path)}")

def create_treasure_content():
    for i in range (10):     
        times=random.randint(1,20)
        with open(file_path, "a") as file:
            file.write(str(i)*times)

    with open(file_path, "a") as file:
        file.write(" "+string_treasue+" ")

    for i in range(9, -1, -1):
        times=random.randint(1,20)
        with open(file_path, "a") as file:
            file.write(str(i)*times)

def SaveToFile(moves_count:int):
    name=input("what is your name :")
    with open(file_save, "a") as file:
        file.write(name+" "+str(datetime.datetime.now())+" "+str(moves_count))

def Game():
    with open(file_path, "r") as file:
        file_Treasure=file.read()

    first_char_index=file_Treasure.find(string_treasue)

    last_char_index=file_Treasure.find(string_treasue)+len(string_treasue)

    print(f'this is first {first_char_index} this is last {last_char_index}')

    findTREASURE=False
    how_many_moves=0
    current_index = 0
    TresureListIndex=list(range(first_char_index,last_char_index,1))
    UserTreasureStatus=[]
    while findTREASURE==False:
        whatdirection=3
        while(whatdirection not in(1, 2)):
            whatdirection=int(input("Where you want to move? [1- forward 2-backwards]"))
        usermovechoose=int(input("How many characters?"))
        if whatdirection == 1:
            usermovechoose=usermovechoose-len(file_Treasure)*(usermovechoose//len(file_Treasure))
        else:
            usermovechoose=-1*usermovechoose-len(file_Treasure)*(usermovechoose//len(file_Treasure))
        current_index=usermovechoose+current_index-len(file_Treasure)*((usermovechoose+current_index)//len(file_Treasure))
        how_many_moves+=1
        print(f'current index {current_index}')
        # print(file_Treasure[int(usermovechoose)])
        #Check if the user hit on one of the "Treasure" word charcter by the index of the charcter in file_Treasure. 
        if ( first_char_index <= int(current_index) < last_char_index):
            print(file_Treasure[int(current_index)])
            UserTreasureStatus.insert(int(current_index)-first_char_index,int(current_index))
            print(sorted(set(UserTreasureStatus)))
            print(TresureListIndex)
            print(type(set(UserTreasureStatus)))
            print(type(set(TresureListIndex)))
        if set(sorted(UserTreasureStatus)) == set(TresureListIndex):
                print(f'done Treasure')
                for i in range(first_char_index,last_char_index,1):
                    print(file_Treasure[i],end='')
                SaveToFile(how_many_moves)
                print(f'how many moves {how_many_moves}')
                findTREASURE=True    


init()
create_treasure_content()
Game()