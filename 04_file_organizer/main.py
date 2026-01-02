'''
=================== .jpg files organiser ================

'''
import os

def file_arrange (files,ext):
    files_ext = [file for file in files if file.endswith(ext)]
    print(files_ext)
    for i, file in enumerate (files_ext):
        os.rename(file, f"photo-{i}{ext}")

if __name__== "__main__":
    files= os.listdir()
    file_arrange(files, ".jpg")