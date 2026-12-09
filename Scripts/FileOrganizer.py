import os
import shutil

#Folder path you want to organize
FOLDER_PATH = os.getcwd() #Current working directory

#File type mapping
FILE_TYPES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'],
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx', '.xltx', '.csv'],
    'Audio': ['.mp3', '.wav', '.aac', '.flac'],
    'Videos': ['.mp4', '.avi', '.mov', '.mkv'],
    'Archives': ['.zip', '.rar', '.tar', '.gz', '.7z'],
    'Scripts': ['.py', '.js', '.html', '.css', '.php', '.rb', '.java', '.json'],
    'Applications':['.exe','.msi','.vbox-extpack','.04-desktop-amd64']
}

#Create folders if they don't exist
for folder in FILE_TYPES.keys(): #creates folders for each file type category
    folder_path = os.path.join(FOLDER_PATH, folder) 
    if not os.path.exists(folder_path): 
        os.makedirs(folder_path)

#Organize files
for file in os.listdir(FOLDER_PATH):
    file_path=os.path.join(FOLDER_PATH,file)

    #skip folders
    if os.path.isdir(file_path):
        continue

    # Get file externsion
    file_ext = os.path.splitext(file)[1].lower() #get the file extension and convert to lower case

    for folder, extensions in FILE_TYPES.items():
        if file_ext in extensions:
            shutil.move(file_path, os.path.join(FOLDER_PATH, folder, file))

print("Files organized successfully ✅")