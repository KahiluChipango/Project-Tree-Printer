use std::fs;
use std::path::Path;

fn print_tree(path: &Path, prefix: String) {
    if let Ok(entries) = fs::read_dir(path) {
        let entries: Vec<_> = entries.filter_map(Result::ok).collect();
        for (i, entry) in entries.iter().enumerate() {
            let name = entry.file_name().into_string().unwrap();
            let connector = if i == entries.len() - 1 { "└── " } else { "├── " };
            println!("{}{}{}", prefix, connector, name);

            if entry.path().is_dir() {
                let new_prefix = format!("{}{}", prefix, if i == entries.len() - 1 { "    " } else { "│   " });
                print_tree(&entry.path(), new_prefix);
            }
        }
    }
}

fn main() {
    let root = Path::new(".");
    println!("📂 {:?}", root.file_name().unwrap_or_default());
    print_tree(root, "".to_string());
}
