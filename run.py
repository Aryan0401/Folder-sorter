import os
import shutil

#Folder names and file extensions
folders = ["IMG", "CSV","EXECUTABLES","PDF"]
IMG = [f for f in os.listdir() if f.endswith('.jpg') or f.endswith('.jpeg') or f.endswith('.png')]
CSV = [f for f in os.listdir() if f.endswith('.csv')]
EXECUTABLES = [f for f in os.listdir() if f.endswith('.exe') or f.endswith('.bat') or f.endswith('.sh')]
PDF = [f for f in os.listdir() if f.endswith('.pdf')]

#creting folders if they don't exist
for folder in folders:
    os.makedirs(folder, exist_ok=True)

print("Folders created: ", folders)

#moving files to respective folders
for img in IMG:
    shutil.move(img, folders[0])
for csv in CSV:
    shutil.move(csv, folders[1])
for exec in EXECUTABLES:
    shutil.move(exec, folders[2])
for pdf in PDF:
    shutil.move(pdf, folders[3])
    