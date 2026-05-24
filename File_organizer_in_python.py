import os
import shutil


#folder path you want to organize
FOLDER_PATH = os.getcwd() #current working directory

#File type mapping
FILE_TYPES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx'],
    'Audio': ['.mp3', '.wav', '.aac', '.flac'],
    'Videos': ['.mp4', '.avi', '.mkv', '.mov'],
    'Archives': ['.zip', '.rar', '.tar', '.gz'],
    'Others': []
}

#Cretaes folders if they don't exist
for folder in FILE_TYPES.keys(): #Iterate through the keys of the FILE_TYPES dictionary
    folder_path = os.path.join(FOLDER_PATH, folder)
    if not os.path.exists(folder_path):   #Check if the folder path does not exist
        os.makedirs(folder_path)

#organize files
for filename in os.listdir(FOLDER_PATH): #Iterate through the files in the FOLDER_PATH
    file_path = os.path.join(FOLDER_PATH, filename)

    #skip folders
    if os.path.isdir(file_path):
        continue

    #get file extension
    file_ext = os.path.splitext(filename)[1].lower() #Get the file extension and convert it to lowercase

    for folder,extensions in FILE_TYPES.items(): #Iterate through the items of the FILE_TYPES dictionary
        if file_ext in extensions: #Check if the file extension is in the list of extensions for the current folder
            shutil.move(file_path, os.path.join(FOLDER_PATH, folder)) #Move the file to the corresponding folder
            break

print("Files organized successfully!")        

