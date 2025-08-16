import os
import shutil


source_folder = r"C:\Users\HP\Desktop\passwrdgnrtr"

file_types = {
    'Images': ['.jpeg', '.jpg', '.gif', '.png', '.bmp'],
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.pptx'],
    'Videos': ['.mp4', '.mkv', '.mov'],
    'Music': ['.mp3', '.wav'],
    'Archives': ['.zip', '.rar', '.tar',],
    'Scripts': ['.py', '.js', '.html', '.css', '.cpp'],
    'Others': []  
}

def create_folder(folder_name):
    folder_path = os.path.join(source_folder, folder_name)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    return folder_path

def organize_files():
    for file in os.listdir(source_folder):
        file_path = os.path.join(source_folder, file)
        if os.path.isfile(file_path):
            file_ext = os.path.splitext(file)[1].lower()
            moved = False
            for folder, extensions in file_types.items():
                if file_ext in extensions:
                    dest_folder = create_folder(folder)
                    shutil.move(file_path, os.path.join(dest_folder, file))
                    moved = True
                    break
            if not moved:
                dest_folder = create_folder('Others')
                shutil.move(file_path, os.path.join(dest_folder, file))
    print("Files have been organized successfully!")

organize_files()
