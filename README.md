# Project Tree Printer

This is a simple Python utility that prints your project directory structure in a clean **tree-style format**.  
It’s useful when you want to **share your project structure with an AI assistant** for explanation, debugging, or documentation — without including unnecessary system files like `.venv` or `__pycache__`.

---

## 📌 Example Output

```
📂 Project1
├── 📁 controllers
│   └── 📄 controller1.py
├── 📁 classes
│   └── 📄 class1.py
├── 📄 main.py
└── 📄 requirements.txt
```

---

## 🚀 How to Use

1. Copy the script into your project folder.
2. Save it as `print_tree.py`.
3. Run it from your project root:

```bash
Python print_tree.py
```

4. Copy the printed **directory tree** and paste it into an AI (like ChatGPT, Copilot, etc.) for context.

---

## ⚙️ Customization

- By default, the script **ignores hidden/system folders**:
  ```
  .git, .venv, __pycache__, node_modules
  ```
- And hidden/system files:
  ```
  .DS_Store
  ```
- You can edit the `IGNORE_DIRS` and `IGNORE_FILES` lists inside the script to customize what gets excluded.

---

## 💡 Use Cases

- Share project structure with AI for **debugging help**.
- Quickly generate a **README project overview**.
- Keep track of your **codebase organization**.

---

## 📄 License

Free to use, modify, and share.
