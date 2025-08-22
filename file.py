import os 
import shutil
#Creating a function for if a path is a path of a file.
def Is_a_file(path):
    print("This is a file!")
    #This takes the path and returns the file name. 
    file_name = os.path.basename(path);
    #This gets the size of the file in bytes.
    size = os.path.getsize(path);
    print(f"This file is called {file_name}, with a size of {size} bytes.");
#Creating a function for if a path is a path of a folder\directory.
def Is_a_dir(path):
    print("This is a directory.")
    folder = os.listdir(path)
    file_list = []
    for file in folder:
        file_list.append(file)
    print(file_list)
#Dictionary linking file extensions to what they actually equal. We'll use the get(), to get the value at certain keys. 
ext_to_folder = {
    "JS": "JavaScript",
    "TS": "TypeScript",
    "PY": "Python",
    "TSX": "React",
    "TXT":"Text Files",

}
while True:
    path = input("Enter a path inside of here: (or 'q' to quit): ")
    if path.lower() == 'q' or 'quit' or '"q"':
        print('Exiting program');
        quit();
    # Checking if this is a file
    if os.path.isfile(path):
     #Runs the function.
     Is_a_file(path);
     #This file extension splits the file name into two: (file, .ext), 0 is the index of file, 1 is the index of the ext, we only focus on the 1: .ext, we then uppercase the ext: .JS
     #It takes the file extension: .JS -> JS
     file_extension = os.path.splitext(path)[1][1:].upper();
     #It takes the file extension: .JS -> JS
     #We then take the uppercased ext .JS, and look for it amongst the dictionary. If it's found, we return it's value, if not, we keep it's name as it's value, that's the purpose
     #of the 2nd parameter in the .get()
     file_extension_name = ext_to_folder.get(file_extension, file_extension);
     #If the file extension folder already exists, quit() since we don't need to make a folder based off it.
     if not os.path.exists(path):
         quit()
    #If the file extension folder doesn't exist, let's make a folder off of it. 
     else: 
         os.mkdir(file_extension_name);
         print(f"Folder called {file_extension_name} has been created.");
# Checking if this is a folder
    elif os.path.isdir(path):
        Is_a_dir(path);
    # See if it's neither a folder or a file
    else:
        print("This is neither a folder or a file, please try again.") 