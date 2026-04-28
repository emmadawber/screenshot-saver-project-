#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Apr 15 11:45:10 2026

@author: emmadawber
"""

import os
import shutil
import time


def get_folder():
    folder = input("Enter folder path: ")
    
    while os.path.isdir(folder) == False:
        print("Folder not found")
        folder = input("Enter folder path: ")
    
    return folder


def get_screenshots(folder):
    screenshot_list = []
    files = os.listdir(folder)
    
    for file in files:
        full_path = os.path.join(folder, file)
        low_name = file.lower()
        
        if os.path.isfile(full_path):
            if "screenshot" in low_name or low_name.endswith(".png") or low_name.endswith(".jpg") or low_name.endswith(".jpeg"):
                screenshot_list.append(full_path)
    
    return screenshot_list


def rule_old_files(screenshot_list):
    old_list = []
    now = time.time()
    limit = 30 * 24 * 60 * 60
    
    for file in screenshot_list:
        file_time = os.path.getmtime(file)
        if now - file_time > limit:
            old_list.append(file)
    
    return old_list


def rule_duplicates(screenshot_list):
    duplicate_list = []
    sizes_seen = []
    
    for file in screenshot_list:
        size = os.path.getsize(file)
        
        if size in sizes_seen:
            duplicate_list.append(file)
        else:
            sizes_seen.append(size)
    
    return duplicate_list


def rule_keep_20(screenshot_list):
    sorted_list = sorted(screenshot_list, key=os.path.getmtime, reverse=True)
    extra_list = []
    
    if len(sorted_list) > 20:
        for file in sorted_list[20:]:
            extra_list.append(file)
    
    return extra_list


def rule_small_files(screenshot_list):
    small_list = []
    
    for file in screenshot_list:
        if os.path.getsize(file) < 100 * 1024:
            small_list.append(file)
    
    return small_list


def rule_messy_names(screenshot_list):
    messy_list = []
    
    for file in screenshot_list:
        name = os.path.basename(file).lower()
        
        if "copy" in name or "(" in name or ")" in name:
            messy_list.append(file)
    
    return messy_list


def show_menu():
    print()
    print("Choose a rule")
    print("1 - screenshots older than 30 days")
    print("2 - duplicate screenshots")
    print("3 - keep only newest 20 screenshots")
    print("4 - very small screenshots")
    print("5 - messy screenshot names")
    print("6 - all rules")


def preview_list(file_list):
    print()
    
    if len(file_list) == 0:
        print("No files matched")
    else:
        print("These files matched:")
        for file in file_list:
            print(os.path.basename(file))


def move_files(file_list, folder):
    moved = 0
    new_folder = os.path.join(folder, "Extra_Screenshots")
    
    if os.path.exists(new_folder) == False:
        os.mkdir(new_folder)
    
    for file in file_list:
        name = os.path.basename(file)
        new_path = os.path.join(new_folder, name)
        
        if os.path.exists(new_path) == False:
            shutil.move(file, new_path)
            moved = moved + 1
    
    return moved


def remove_repeats(file_list):
    new_list = []
    
    for file in file_list:
        if file not in new_list:
            new_list.append(file)
    
    return new_list


def main():
    folder = get_folder()
    screenshot_list = get_screenshots(folder)
    
    print()
    print("Screenshot files found:", len(screenshot_list))
    
    if len(screenshot_list) == 0:
        print("No screenshots were found")
        return
    
    show_menu()
    choice = input("Enter choice 1-6: ")
    
    chosen_files = []
    
    if choice == "1":
        chosen_files = rule_old_files(screenshot_list)
    
    elif choice == "2":
        chosen_files = rule_duplicates(screenshot_list)
    
    elif choice == "3":
        chosen_files = rule_keep_20(screenshot_list)
    
    elif choice == "4":
        chosen_files = rule_small_files(screenshot_list)
    
    elif choice == "5":
        chosen_files = rule_messy_names(screenshot_list)
    
    elif choice == "6":
        chosen_files = chosen_files + rule_old_files(screenshot_list)
        chosen_files = chosen_files + rule_duplicates(screenshot_list)
        chosen_files = chosen_files + rule_keep_20(screenshot_list)
        chosen_files = chosen_files + rule_small_files(screenshot_list)
        chosen_files = chosen_files + rule_messy_names(screenshot_list)
        chosen_files = remove_repeats(chosen_files)
    
    else:
        print("Invalid choice")
        return
    
    preview_list(chosen_files)
    
    if len(chosen_files) == 0:
        return
    
    answer = input("Move these files? yes or no: ")

    if answer.lower() == "yes":
        moved_total = move_files(chosen_files, folder)
        print()
        print("Done")
        print("Files moved:", moved_total)
        print("They were moved to Extra_Screenshots")
        print("Program finished. Files were sorted into a new folder.")
    else:
        print()
        print("No files were moved")


main()
