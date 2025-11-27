
import os
import shutil

folder_path = input("Give your folder's path: ")


files = os.listdir(folder_path)

path = r"C:\Users\debni\OneDrive\Desktop\coding\practise\python\file-organizer"


folder_names = ["images", "text", "document"]

for folder in folder_names:
    if os.path.exists(folder):
        pass
    else:
        os.mkdir(folder)

folders = {
    "images": [".jpg", ".png", ".jpeg"],
    "text":  [".txt", ".py", ".js", ],
    "document": [".doc", ".docx", ",xls"]
}


for file in files:
    name, ext = os.path.splitext(file)
    for foldername, extensions in folders.items():
        exten = extensions
        print(exten)
        for i in exten:
            if i == ext:
                
                shutil.move(
                    os.path.join(path, "newone", file),
                    os.path.join(path, foldername, file)

                )
            else:
                pass