import pygame

# Tree node class for better processing
class Tree:
    def __init__(self):
        self.children = []

def readfileinput(filename:str) -> str:
    with open(filename, 'r') as f:
        # return the first line, as every file only possesses one
        return f.readline().removesuffix("\n")

def converttotree(string:str) -> Tree:
    # returns the Tree object converted from the given string
    def helper(recursivestring:str, currenttree:Tree) -> tuple[str, Tree]:
        while recursivestring[0] == "(":
            recursivestring, temptree = helper(recursivestring[1::], Tree()) # go one depth deeper as there is an open parenthesis and create new subtree
            currenttree.children.append(temptree) # add the subtree to the children of the current node
            if recursivestring == "": # ends the loop when the string is fully read
                break

        return recursivestring[1::], currenttree # returns the stripped string and the subtree

    tempstr, finaltree = helper(string, Tree())
    return finaltree.children[0] # return the final tree, remove the current root as there needs to be a Tree object given but not needed

def getnodemul(tree:Tree) -> list[int]:
    # returns the multiplied count of children for every leaf, as mentioned in the documentation
    erglist = []

    def helper(recursivetree:Tree, currval:int, treerow) -> None:
        if len(erglist) < treerow:
            erglist.append([])

        # add the value of that leaf to the list
        erglist[treerow-1].append(currval)

        for child in recursivetree.children:
            helper(child, currval*len(recursivetree.children), treerow=treerow+1) # calls the function again, and multiplies the count of children of the current node to the value given

    helper(tree, 1, treerow=1)
    return erglist

def getnodedepth(tree:Tree) -> list[int]:
    # returns the depth of every leaf in a list
    erglist = []

    def helper(recursivetree: Tree, depth: int) -> None:
        if not recursivetree.children:
            erglist.append(depth)
            return

        for child in recursivetree.children:
            helper(child, depth +1)

    helper(tree, 0)
    return erglist

def getmaxtreeheight(treestring:str) -> int:
    depth = 0
    max_depth = 0
    for ch in treestring:
        if ch == '(':
            depth += 1
            if depth > max_depth:
                max_depth = depth
        elif ch == ')':
            depth -= 1
    return max_depth

def drawtree(tree:Tree, treeheight:int, filename:str, screensize:tuple[int,int]) -> None:
    imgsurface = pygame.Surface(screensize)
    screen = pygame.Surface((screensize[0], screensize[1]//2))

    def drawtree_helper(treepart:Tree, size:tuple[int, int], offset:tuple[int, int], depth:int, oldpointcoords:tuple[int, int]) -> None:
        # adjust varaibles for the position / size of the shapes
        border = 2
        nodesize = size[1]//15
        newcentercoords = (offset[0] + size[0] // 2, offset[1] + size[1] // 2)
        if depth != treeheight-1 and len(treepart.children) == 0:
            size = size[0], size[1]*(treeheight-depth)

        # draw the rectangle
        temprec = pygame.Rect(offset[0]+border, offset[1]+border, size[0]-2*border, size[1]-2*border)
        pygame.draw.rect(screen, (255, 0, 0), temprec)

        # draw the nodes of the tree
        pygame.draw.circle(screen, (0, 0, 0), newcentercoords, nodesize, 0) # (offset[0]+size[0]//2, offset[1]+size[1]//2)

        # drawing the lines / connection between the nodes
        if oldpointcoords is not None:
            pygame.draw.line(screen, (0, 0, 0), oldpointcoords, newcentercoords, 1)

        # take recursive step - draw children
        # the new Rectangle size of the children
        newsize = (size[0] // len(treepart.children), size[1])
        for idx, child in enumerate(treepart.children):
            # calculate the new offset of the rectangle
            newoffset = (offset[0]+newsize[0]*idx, offset[1]+newsize[1])
            drawtree_helper(child, newsize, newoffset, depth+1, newcentercoords)

    size = (screensize[0], screensize[1]//treeheight //2)
    drawtree_helper(tree, size, (0, 0), 0, None)
    screen_mirror = pygame.transform.rotate(screen, 180)
    imgsurface.blit(screen, (0, 0))
    imgsurface.blit(screen_mirror, (0, screensize[1]//2))
    pygame.image.save(imgsurface, filename)


def isdrehfreudig(filename:str="testfiles/drehfreudig01.txt", returndata=False) -> bool:
    inputstring = readfileinput(filename)  # sets the var to the parenthesis notation of the tree
    inptree = converttotree(inputstring)  # this converts the string into an object of the Tree class for better processing

    # get the multiplied count of the children for every leaf
    nodesmul = getnodemul(inptree)
    # get the depth of every leaf
    nodedepth = getnodedepth(inptree)

    # later for drawing the tree
    maxheight = max(nodedepth) +1
    # checking if the lists are the same in reverse to detect if squares match
    if returndata:
        return nodedepth == nodedepth[::-1] and nodesmul[-1] == nodesmul[-1][::-1], inptree, maxheight
    else:
        return nodedepth == nodedepth[::-1] and nodesmul[-1] == nodesmul[-1][::-1]

def drehfreudig(filename:str="testfiles/drehfreudig01.txt") -> None:

    # check if the tree is drehfreudig and grab data like the
    erg, inptree, maxheight= isdrehfreudig(filename, returndata=True)

    print(f"Für den Baum aus \"{filename}\" ist die Ausgabe:", end=" ")
    # checking if the lists are the same in reverse
    if erg:
        print("Baum ist drehfreudig!")
        # saving an image of the tree
        drawtree(inptree, maxheight, filename=f"image_{filename.removeprefix('testfiles/')}.png", screensize=(1000, 1000))
    else:
        print("Baum ist nicht drehfreudig!")

if __name__ == "__main__":
    drehfreudig(filename=f"testfiles/drehfreudig01.txt")

###
# current outputs:
# 01 Baum ist drehfreudig!
# 02 Baum ist nicht drehfreudig!
# 03 Baum ist nicht drehfreudig!
# 04 Baum ist drehfreudig!
# 05 Baum ist nicht drehfreudig!
# 06 Baum ist drehfreudig!
# 07 Baum ist nicht drehfreudig!
# 08 Baum ist drehfreudig!
# 09 Baum ist nicht drehfreudig!
# 10 Baum ist drehfreudig!
# 11 Baum ist nicht drehfreudig!
# 12 Baum ist nicht drehfreudig!
# 13 Baum ist drehfreudig!
# 14 Baum ist nicht drehfreudig!
# 15 Baum ist drehfreudig!
###