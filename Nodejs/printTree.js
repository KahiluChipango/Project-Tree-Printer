const fs = require("fs");
const path = require("path");

function printTree(dir, prefix = "") {
  const items = fs.readdirSync(dir).filter(f => ![".git", ".venv", "node_modules", "__pycache__"].includes(f));
  items.forEach((item, index) => {
    const fullPath = path.join(dir, item);
    const isLast = index === items.length - 1;
    const connector = isLast ? "└── " : "├── ";
    console.log(prefix + connector + item);

    if (fs.lstatSync(fullPath).isDirectory()) {
      printTree(fullPath, prefix + (isLast ? "    " : "│   "));
    }
  });
}

console.log("📂 " + path.basename(process.cwd()));
printTree(process.cwd());
