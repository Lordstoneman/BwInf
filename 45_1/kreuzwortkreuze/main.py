import copy

def read_wordlist(filename):
    with open(filename, 'r') as f:
        wordlist = [word.strip() for word in f.readlines()]
    return wordlist

def read_cross(filename):
    with open(filename, 'r') as f:
        cross = [[x for x in line] for line in f.read().strip().split("\n")]
    return cross

def simple_backtracking(wordlist, cross):
    pass

if __name__ == "__main__":
    wordlist = read_wordlist("wortliste.txt")
    # print(len(wordlist))
    cross = read_cross("testfiles/kreuz0a.txt")
    print(*cross, sep="\n")


    print(simple_backtracking(wordlist, cross))