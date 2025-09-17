import os

# Folders and files to ignore
IGNORE_DIRS = {'.git', '.venv', '__pycache__', 'node_modules'}
IGNORE_FILES = {'.DS_Store'}


def print_tree(startpath, prefix=""):
    items = [i for i in os.listdir(startpath) if i not in IGNORE_DIRS and i not in IGNORE_FILES]
    items.sort()

    for index, item in enumerate(items):
        path = os.path.join(startpath, item)
        connector = "└── " if index == len(items) - 1 else "├── "

        if os.path.isdir(path):
            print(prefix + "📁 " + connector + item)
            new_prefix = prefix + ("    " if index == len(items) - 1 else "│   ")
            print_tree(path, new_prefix)
        else:
            print(prefix + "📄 " + connector + item)


if __name__ == "__main__":
    project_path = os.path.abspath(".")  # current folder
    print("📂 " + os.path.basename(project_path))
    print_tree(project_path)
