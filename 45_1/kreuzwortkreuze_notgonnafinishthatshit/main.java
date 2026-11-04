import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.io.IOException;


public class main {
    public static void main(String[] args) {
        // Read the wordlist from the file
        try {
            ArrayList<String> wordlist = readLinesFromFile("wortliste.txt");
        } catch (IOException e1) {
            System.err.println("Fehler beim Lesen der Datei: " + e1.getMessage());
        }

        // read the input file
        try {
            char[][] letters = readInputFile("testfiles/kreuz0a.txt");
            for (char[] a : letters) {
                for (char b : a) {
                    System.out.print(b);
                    System.out.print(" ");
                }
                System.out.println();
            }
        } catch (IOException e2) {
            System.err.println("Fehler beim Lesen der Datei: " + e2.getMessage());
        }

        // call backtracking function
        solve_puzzle(new char[4][4], 0, wordlist, possible_letters);
    }

    public static char[][] solve_puzzle(char[][] solved, int depth, ArrayList<String> wordlist, String[][] possible_letters) {
        int[][][] crossword_positions = {{{0,1}, {1,1}, {2,1}, {3,1}}, {{0,2}, {1,2}, {2,2}, {3,2}}, {{1,0}, {1,1}, {1,2}, {1,3}}, {{2,0}, {2,1}, {2,2}, {2,3}}};
        int[][][] overlapping = {{{2, 1}, {3, 1}}, {{2, 2}, {3, 2}}, {{0, 1}, {1, 1}}, {{0, 2}, {1, 2}}}
        for (String word : wordlist) {
            boolean matches = True;
            for (int i = 0; i < 4; i++) {
                char this_letter = word.charAt(i);
                if
            }
            if (matches) {
                solve_puzzle(solved, depth+1, wordlist, possible_letters)
            }
        }

        return solved
    }


    public static ArrayList<String> readLinesFromFile(String filePath) throws IOException {
        return new ArrayList<>(Files.readAllLines(Paths.get(filePath)));
    }
    public static char[][] readInputFile(String filePath) throws IOException {
        ArrayList<String> lines = new ArrayList<>(Files.readAllLines(Paths.get(filePath)));
        int[][][] crossword_positions = {{{0,1}, {1,1}, {2,1}, {3,1}}, {{0,2}, {1,2}, {2,2}, {3,2}}, {{1,0}, {1,1}, {1,2}, {1,3}}, {{2,0}, {2,1}, {2,2}, {2,3}}};
        char[][] return_value = new char[4][4];
        for (int i = 0; i < 4; i++) {
            for (int j = 0; j < 4; j++) {
                return_value[i][j] = lines.get(crossword_positions[i][j][0]).charAt(crossword_positions[i][j][1]);
            }
        }
        return return_value;
    }
}