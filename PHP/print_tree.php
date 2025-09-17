<?php
function printTree($dir, $prefix = "") {
    $ignore = ['.git', '.venv', '__pycache__', 'node_modules', '.DS_Store'];
    $items = array_diff(scandir($dir), array('..', '.'));
    $items = array_values(array_filter($items, fn($i) => !in_array($i, $ignore)));

    foreach ($items as $index => $item) {
        $isLast = $index === array_key_last($items);
        $connector = $isLast ? "└── " : "├── ";
        echo $prefix . $connector . $item . PHP_EOL;

        if (is_dir("$dir/$item")) {
            $newPrefix = $prefix . ($isLast ? "    " : "│   ");
            printTree("$dir/$item", $newPrefix);
        }
    }
}

echo "📂 " . basename(getcwd()) . PHP_EOL;
printTree(".");
