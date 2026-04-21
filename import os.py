import os
import random

file_path = r"c:\Users\Admin\visualstudio\DevSecOps\Projectmid\treasure.txt"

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
        file.write(" Treasure ")

    for i in range(9, -1, -1):
        times=random.randint(1,20)
        with open(file_path, "a") as file:
            file.write(str(i)*times)

init()
create_treasure_content()