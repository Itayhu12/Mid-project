##### please comment out lines of each question to see output



############## q2 file size ###############
def GetFileSize(path):
    '''
    Parameters:
        path (str): Path to the file whose size should be measured.

    Returns:
        int: The file size in bytes.
    '''
    import os
    if not os.path.isfile(path):
        raise FileNotFoundError("File not found")
    
    return os.path.getsize(path)

# userinput=input("file path : ")
# userinput = userinput.strip('"').replace("\\", "/")
# try:
#     size = GetFileSize(userinput)
#     print(f'{size/1024} KB')
# except FileNotFoundError:
#     print("no file in path")



########## q3 validate string #########
def ValidateStringFormat (string:str,Error=None):
    '''
    This function recive string and validate :
        Starts with 3 uppercase letters
        Followed by 4 digits
        Followed by 2 lowercase letters
   
    Parameters:
        string (str): The string to validate.
        Error: Unused placeholder kept for backwards compatibility.

    Returns:
        bool: True if all checks pass, False otherwise.
    '''
    for i in range(3):
        if not string[i].isupper():
            print("First 3 not upper")
            return False
    for i in range(3,7,1):
        if not string[i].isdigit():
            print("The chrchter 4-7 not digit")
            return False
    for i in range(8,9,1):
        if not string[i].islower():
            print("The last 2 charcter is not lower")
            return False
    return True

# a="ASX3433ca" # change the string as you like
# print(ValidateStringFormat(a))

##########  q4 sum of list ############
def GetSumSize(fileslist:list):
    """
    Parameters:
        fileslist (list): A list of file paths (strings) whose sizes should
        be added together.

    Returns:
        int: The total size, in bytes, of all existing files in the list.
        Returns 0 if the list is empty or none of the paths exist.
    """
    import os
    size=0
    for i in fileslist:
        if not os.path.exists(i):
            print(f'File doesnot exist \n*** {i}')
            continue
        size=size+os.path.getsize(i)
    return size    

# fileslist=["file1.txt","file2.txt","q2-5.py"]
# print(f'the sum of the list files {GetSumSize(fileslist)/1024} KB')



############### q5 GetWordsFromFile ###############
def GetWordsFromFile(file_path):
    '''
        GetWordsFromFile that receives a string representing a filename
        and returns a list of all unique words that appeared in the file (no duplicates).
        Parameters:
            file_path (str): Path to the text file to read. The file is
            expected to contain one word (or token) per line.

        Returns:
            set[str]: A set containing each unique line from the file with
            newline characters removed.
    '''
    with open(file_path, "r") as file:
        a=file.readlines()
        #strip the \n new line
        b={i.replace('\n','') for i in a}
    return (b)

# file="file.txt" #change the path if you need
# print(GetWordsFromFile(file))


############# q7 Write Reverse ##################
def WriteReverse(in_file, out_file):
    '''
        The function read the input file and write its contents reversed
        (from end to beginning) into the output file.
        Parameters:
            in_file (str): Path to the source text file to read from.
            out_file (str): Path to the destination text file to write to.
            If it already exists, its contents will be replaced.

        Returns:
            None
    '''
    with open(in_file, 'r', encoding='utf-8') as infile:
        content = infile.read()

    reversed_content = ""
    for char in content:
        reversed_content = char + reversed_content

    with open(out_file, 'w', encoding='utf-8') as outfile:
        outfile.write(reversed_content)

WriteReverse("file1.txt", "file2.txt")