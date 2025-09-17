import java.io.File;

public class ProjectTree {
    public static void printTree(File folder, String prefix) {
        File[] files = folder.listFiles();
        if (files == null) return;

        for (int i = 0; i < files.length; i++) {
            File file = files[i];
            boolean last = (i == files.length - 1);

            System.out.println(prefix + (last ? "└── " : "├── ") + file.getName());
            if (file.isDirectory()) {
                printTree(file, prefix + (last ? "    " : "│   "));
            }
        }
    }

    public static void main(String[] args) {
        File root = new File("."); // current directory
        System.out.println("📂 " + root.getName());
        printTree(root, "");
    }
}
