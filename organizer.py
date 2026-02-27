import os
import shutil
import json 
from google import genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY") 
client = genai.Client(api_key=API_KEY)

script_directory = os.path.dirname(os.path.abspath(__file__))
memory_file = os.path.join(script_directory, "saved_category.json")

# 2. Ask the user for the target directory and validate it
while True:
    target_directory = input("Please enter the full path of the folder you want to sort: ").strip()
    target_directory = target_directory.strip('"').strip("'")
    
    if os.path.isdir(target_directory):
        print(f"Target folder accepted: {target_directory}\n")
        break
    else:
        print("Error: That folder does not exist. Please try again.\n")

#Load or create memory
if os.path.exists(memory_file):
    with open(memory_file, "r") as f:
        file_categories = json.load(f)
    print("Memory loaded from local file!")
else:
    file_categories = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
        "Audio": [".mp3", ".wav"],
        "Executables": [".exe", ".msi"],
        "Archives": [".zip", ".rar"],
        "Code": [".c", ".cpp", ".py"]
    }
    

def save_memory():
    with open(memory_file, "w") as f:
        json.dump(file_categories, f, indent=4)
    print("The memory was saved locally.")


def ask_ai_for_category(extension):
    prompt = f"I am sorting files on my computer. What is the best, general category name for a file with the extension '{extension}'? Reply with EXACTLY ONE WORD (e.g., Fonts, Spreadsheets, Design, System). Do not use spaces, punctuation, or special characters."
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        folder_name = response.text.strip().capitalize()
        return folder_name
    except Exception as e:
        print(f"AI Error: {e}")
        return "Unsorted"


# Sorting loop
for filename in os.listdir(target_directory):
    full_path = os.path.join(target_directory, filename)

    if os.path.isdir(full_path) or filename == "saved_category.json": 
        continue

    _, file_extension = os.path.splitext(filename)
    file_extension = file_extension.lower()

    category_found = False
    
    # Searching in memory
    for category_name, accepted_extensions in file_categories.items():
        if file_extension in accepted_extensions:
            destination_folder_path = os.path.join(target_directory, category_name)

            if not os.path.exists(destination_folder_path):
                os.makedirs(destination_folder_path)

            final_destination_path = os.path.join(destination_folder_path, filename)
            shutil.move(full_path, final_destination_path)
            print(f"Moved automatically From Memory: {filename} -> {category_name}")
            
            category_found = True
            break
            
    # If it's not in memory
    if not category_found:
        print(f"Unknown extension found: {file_extension}. Asking AI...")
        
        ai_category = ask_ai_for_category(file_extension)
        print(f"AI suggested folder: {ai_category}")
        
        # Add to dictionary 
        if ai_category not in file_categories:
            file_categories[ai_category] = []
        file_categories[ai_category].append(file_extension)
        
        save_memory()
        
        ai_folder_path = os.path.join(target_directory, ai_category)
        if not os.path.exists(ai_folder_path):
            os.makedirs(ai_folder_path)
            
        final_destination_path = os.path.join(ai_folder_path, filename)
        shutil.move(full_path, final_destination_path)
        print(f"Moved via AI: {filename} -> {ai_category}")