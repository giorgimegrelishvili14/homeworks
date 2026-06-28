import os
import json


# 1. ფაილის სრული გზის დაბრუნება

def get_full_path(filename):
    with open(filename, "a", encoding="utf-8"):
        return os.path.abspath(filename)


# 2. ფაილის კონტენტის წაკითხვა

def read_file_content(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)


# 3. ფაილში ახალი ლექსიკონების დამატება

def append_to_file(filename, data):
    with open(filename, "r", encoding="utf-8") as file:
        content = json.load(file)

    content.extend(data)

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(content, file, ensure_ascii=False, indent=2)


# 4. ფაილის კონტენტის განახლება

def update_file_content(filename, new_content):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(new_content, file, ensure_ascii=False, indent=2)