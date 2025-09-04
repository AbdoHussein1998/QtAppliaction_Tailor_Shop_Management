#HelperFunctions.py

import os

def get_all_ui_files():
    ui_files = []
    for root, dirs, files in os.walk('ui'):
        for file in files:
            if file.endswith('.ui'):
                ui_files.append(os.path.join(root, file))
    return ui_files

def get_ui_file(filename):
    ui_files = get_all_ui_files()
    for file in ui_files:
        if os.path.basename(file) == filename:
            print(f"Found UI file: {file}")
            return file
        
    print(f"UI file '{filename}' not found.")
    return None
