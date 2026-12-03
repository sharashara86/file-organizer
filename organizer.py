import os
import shutil
dir={"image":[".jpg",".png",".gif"],
     "PDFs":[".pdf"],
       "videos" : [".mp4",".mkv",".avi"],
       "code" : ["'py",".java",".c",".copy",".js",".html"],
       "Documnets"  : [".txt",".docx",".pptx",".xlsx" ]}
def get_category(extension):
    for category,extensions in dir.items():
        if extension in extensions:
            return category
    return "Others"    

def organize(folder,dry_run=True):
    for filename in os.listdir(folder):
        source=os.path.join(folder,filename)
        if not os.path.isfile(source):
            continue
    
    extension =os.path.splitext(filename)[1].lower()
    category=get_category(extension)
    destination_folder=os.path.join(folder,category)

    if dry_run:
        print(filename,"->",category)
    else:
        os.makedirs(destination_folder,exist_ok=True)
        shutil.move(source,os.path.join(destination_folder,filename))
        print("Moved: ",filename,"->",category)
folder = input('Enter the folder path: ').strip().strip('"')
if not os.path.isdir(folder):
    print("Folder not found")
else :
    organize(folder, dry_run=True)  
    confirm = input("move the fie now? (y/n): ")
    if confirm.lower()=='y':
        organize(folder,dry_run=False)
        print("Done!")

 
