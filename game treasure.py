# please note that this game you can move byond the list length .
# you will loop back to the start and start counting the index.
# - Example: file length = 100, current index = 10.
#     * forward 250  -> moves 250 % 100 = 50, new index = 60
#     * forward 100  -> moves 0, stays at index 10
#     * backwards 30 from index 10 -> wraps to index 80
# 

import os
import random
import datetime
import json

file_path = r"treasure.txt"
file_save = r"scores.json"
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
    #print(f"File exists: {os.path.exists(file_path)}")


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
    data = {
        "name": name,
        "score": moves_count,
        "date": datetime.datetime.now().isoformat()
    }
    scores = []
    if os.path.exists(file_save):
        with open(file_save, "r") as f:
            try:
                scores = json.load(f)
            except json.JSONDecodeError:
                scores = []

    scores.append(data)

    # Lower score is better because score is the number of moves.
    scores = sorted(scores, key=lambda item: item["score"])[:10]

    with open(file_save, "w") as f:
        json.dump(scores, f, indent=4)

def Read10BestScors():
    if not os.path.exists(file_save):
        print("No scores yet")
        return

    with open(file_save, "r") as file:
        scores = json.load(file)

    for place, score_data in enumerate(scores, start=1):
        print(f'{place}. {score_data["name"]} - {score_data["score"]} moves')

def Game():
    with open(file_path, "r") as file:
        file_Treasure=file.read()

    first_char_index=file_Treasure.find(string_treasue)

    last_char_index=file_Treasure.find(string_treasue)+len(string_treasue)

    #print(f'this is first {first_char_index} this is last {last_char_index}')

    findTREASURE=False
    how_many_moves=0
    current_index = 0
    TresureListIndex=list(range(first_char_index,last_char_index,1))
    UserTreasureStatus=[]
    while findTREASURE==False:
        
        whatdirection=3
        while(whatdirection not in(1, 2)):
            whatdirection=input("Where you want to move? [1- forward 2-backwards]")
            if whatdirection.isdigit():
                whatdirection=int(whatdirection)
        
        usermovechoose="a"
        while not (usermovechoose.isdigit()):
            usermovechoose=input("How many characters?")
        usermovechoose=int(usermovechoose)
        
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
            print("***************   ", file_Treasure[int(current_index)],"    ******************")
            UserTreasureStatus.insert(int(current_index)-first_char_index,int(current_index))
            #print(sorted(set(UserTreasureStatus)))
            #print(TresureListIndex)
        if set(sorted(UserTreasureStatus)) == set(TresureListIndex):
                print(f'done Treasure')
                for i in range(first_char_index,last_char_index,1):
                    print(file_Treasure[i],end='')
                    print('')
                SaveToFile(how_many_moves)
                print(f'how many moves {how_many_moves}')
                findTREASURE=True    


init()
create_treasure_content()
Game()
