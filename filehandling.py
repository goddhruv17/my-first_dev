# f = open("garba.txt", "r")
# data = f.read()
# print (data)

# f.close()
"""
FOLDER
mkdir -> to create a new folder/directory ......directories are used to organise files
rmdir -> to remove any folder / directory
"""



"""
FILES
x -> This mode will only create the file and if already exists we will get an error back
w -> Agar file exists nahi kr rhi hai so this mode will create  one and insert the content inside the file.
a
r

f = open

"""
# Mode 1 : x -> just to create the file 
# open ("Garba.txt", "x")

# Mode :2 w -> if there is any content inside the file so the new one will replace the old one
# file = open("Garba.txt", "w")
# file.write("khelo garba khub khelo din raat khelo ")
# file.write("Enjoy kro job hi job hai")

#MODE 3 : a -> add the text at the last.
# file = open("Garba.txt", "a")
# file.write("\n This message is newly added")

# MODE 4: r -> read the content inside the file
# file = open("Garba.txt", "r")
# print(file.read())

# with open("sample.txt","w") as file:
#     file.write("This is new file")

# CRUD - CREATE, READ, UPDATE, DELETE

# os.remove("garba.txt")

from pathlib import Path
import os
import shutil
import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="File & Folder Manager", page_icon="📁", layout="centered")

st.title("📁 File & Folder Manager")
st.markdown("Easily Create, Read, Update, and Delete your files and folders.")

# --- SIDEBAR NAVIGATION ---
mode = st.sidebar.radio("Select Operation Mode", ["📄 File Operations", "📂 Folder Operations"])

# ==========================================
#             FILE OPERATIONS
# ==========================================
if mode == "📄 File Operations":
    st.header("📄 File Operations")
    
    file_path = st.text_input("Enter File Path/Name (e.g., test.txt):")
    
    if file_path:
        p = Path(file_path)
        
        # Action selector
        action = st.radio("Choose Action", ["Create", "Read", "Update", "Delete"], horizontal=True)
        
        # 1. CREATE FILE
        if action == "Create":
            if st.button("➕ Create File"):
                if p.exists():
                    st.warning("File already exists!")
                else:
                    p.touch()
                    st.success(f"File '{file_path}' created successfully!")
                    
        # 2. READ FILE
        elif action == "Read":
            if st.button("📖 Read File"):
                if p.is_file():
                    content = p.read_text()
                    st.text_area("File Content:", value=content, height=200, disabled=True)
                else:
                    st.error("File does not exist or is not a file!")
                    
        # 3. UPDATE FILE
        elif action == "Update":
            st.subheader("Update Options")
            update_choice = st.selectbox("What do you want to do?", ["Rename", "Overwrite", "Append"])
            
            if update_choice == "Rename":
                new_name = st.text_input("Enter New Name:")
                if st.button("✏️ Rename File"):
                    if p.exists():
                        new_p = Path(new_name)
                        p.rename(new_p)
                        st.success(f"Renamed successfully to '{new_name}'!")
                    else:
                        st.error("File not found!")
                        
            elif update_choice == "Overwrite":
                new_data = st.text_area("Enter content to overwrite:")
                if st.button("📝 Overwrite File"):
                    if p.is_file():
                        p.write_text(new_data)
                        st.success("File overwritten successfully!")
                    else:
                        st.error("File not found!")
                        
            elif update_choice == "Append":
                append_data = st.text_area("Enter content to append:")
                if st.button("➕ Append Data"):
                    if p.is_file():
                        with open(p, 'a') as file:
                            file.write("\n" + append_data)
                        st.success("Data appended successfully!")
                    else:
                        st.error("File not found!")
                        
        # 4. DELETE FILE
        elif action == "Delete":
            st.warning(f"Are you sure you want to delete '{file_path}'?")
            if st.button("🗑️ Delete File"):
                if p.is_file():
                    p.unlink()
                    st.success("File deleted successfully!")
                else:
                    st.error("File not found!")

# ==========================================
#            FOLDER OPERATIONS
# ==========================================
elif mode == "📂 Folder Operations":
    st.header("📂 Folder Operations")
    
    folder_path = st.text_input("Enter Folder Path/Name (e.g., my_folder):")
    
    if folder_path:
        p = Path(folder_path)
        
        # Action selector
        action = st.radio("Choose Action", ["Create", "List Contents", "Rename", "Delete"], horizontal=True)
        
        # 1. CREATE FOLDER
        if action == "Create":
            if st.button("➕ Create Folder"):
                if p.exists():
                    st.warning("Folder already exists!")
                else:
                    p.mkdir(parents=True)
                    st.success(f"Folder '{folder_path}' created successfully!")
                    
        # 2. LIST FOLDER CONTENTS
        elif action == "List Contents":
            if st.button("🔍 Show Contents"):
                if p.is_dir():
                    items = list(p.iterdir())
                    if items:
                        st.write(f"Contents of **{folder_path}**:")
                        for item in items:
                            icon = "📄" if item.is_file() else "📂"
                            st.write(f"{icon} {item.name}")
                    else:
                        st.info("This folder is empty.")
                else:
                    st.error("Folder not found!")
                    
        # 3. RENAME FOLDER
        elif action == "Rename":
            new_name = st.text_input("Enter New Folder Name:")
            if st.button("✏️ Rename Folder"):
                if p.is_dir():
                    new_p = Path(new_name)
                    p.rename(new_p)
                    st.success(f"Folder renamed to '{new_name}' successfully!")
                else:
                    st.error("Folder not found!")
                    
        # 4. DELETE FOLDER (With shutil)
        elif action == "Delete":
            st.error("⚠️ Warning: This will delete the folder and ALL files/subfolders inside it.")
            if st.button("🗑️ Force Delete Folder"):
                if p.is_dir():
                    # Yahan shutil.rmtree() ka use kiya hai bhare hue folder ko udane ke liye
                    shutil.rmtree(p)
                    st.success("Folder and all its contents deleted successfully!")
                else:
                    st.error("Folder not found!")


def create_folder():
    name = input("Tell your folder name:-")
    p = Path(name)

    if p.exists():
        print("this folder name already exists please try again")
        create_folder()
    else:
        p.mkdir()
        print("folder created sucessfully !")

def read_folder():
    p = Path("")
    names = list(p.rglob("*"))

    return names

def update_folder():
    read_folder()
    name = input("Which folder you want to update:-")
    old_p = Path(name)

    if old_p.exists():
        new_name = input("tell new folder name:-")
        new_p = Path(new_name)
        old_p.rename(new_p)
        print("folder name changed successfully")
    else:
        print("no such folder exists please try again")
        update_folder()
def delete_folder():
    name = input("Tell your folder name:- ")
    p = Path(name)

    if not p.exists():
        print("this folder name does not exist please try again ")
        delete_folder()
    else:
        shutil.rmtree(p)
        print("folder deleted successfully !")




    
def create_file():
    name = input("tell your file name with extension")
    p = Path(name)

    if p.exists():
        print("file already exists please try again")
        create_file()
    else:
        with open(p,"w") as file:
            data = input("what you want to write :")
            file.write(data)
            print("sucessfully created")

def read_file():
    name = input("tell your file name with extension:- ")
    p = Path(name)
    if p.exists() and p.is_file():
        with open(p, "r") as file:
            data = file.read()
            print("\n\n\n ypur file data is \n\n\n")
            print(data)

def delete_file():
    name = input("tell your file name with extension :- ")
    p = Path(name)

    if p.exists() and p.is_file():
        os.remove(p)
        print("file deleted succesfully")
    else:
        print("no such file exist please try again")
        delete_file()

def update_file():
    names = read_folder()
    for i in names:
        i = str(i)
        p = Path(i)
        if p.is_file():
            print(i)

    name = input("which file you want to update :")
    p = Path(name)

    if p.exists() and p.is_file():
        print("press 1 to change the file name : ")
        print("press 2 to overewrite the file : ")
        print("press 3 to append something in your file ")

        check = int(input("Tell your output :- "))

        if check == 1:
            new_name = input("Tell the new name :- ")
            new_p = Path(new_name)
            p.rename(new_p)

        elif check == 2:
            with open(p,'w') as file:
                data = input("what do you want to overwrite:- ")
                file.write(data)
                print("overwritten successfully ")

        elif check == 3:
            with open(p,'a') as file:
                data = input("what do you want to append:- ")
                file.write(" "+ data)
                print("appended successfully ")
            

    else:
        print("no such file exists please try again ")
        update_file()   


print("Press 1 for creating new folder :")
print("Press 2 for Reading any folder:")
print("Press 3 for Updating any folder:")
print("Press 4 for Deleting any folder:")
print("Press 5 for creating new file :")
print("Press 6 for Reading any file:")
print("Press 7 for Updating any file:")
print("Press 8 for Deleting any file:")

res = int(input("Tell your response:-"))

if res == 1:
    create_folder()

if res == 2:
    read_folder()

if res ==3:
    update_folder()

if res == 4:
    delete_folder()

if res == 5:
    create_file()

if res == 6:
    read_file()

if res == 7:
    update_file() 

if res == 8:
    delete_file()

