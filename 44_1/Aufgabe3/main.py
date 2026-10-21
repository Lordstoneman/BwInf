import numpy as np

def readfileinput(filename):
    with open(filename, 'r') as f:
        # paths
        numberlines = int(f.readline().strip())

        line_coords = []
        for i in range(numberlines):
            line = f.readline().strip().split()
            line = [(int(line[2*i]), int(line[2*i+1])) for i in range(2)]
            line_coords.append(line)

        # polygons/lakes
        numberpolygons = int(f.readline().strip())

        polygons = []
        for i in range(numberpolygons):
            numberedges = int(f.readline().strip())
            edges = []
            for j in range(numberedges):
                edge = f.readline().strip().split()
                edges.append((int(edge[0]), int(edge[1])))

            polygons.append(edges)

    return line_coords, polygons

# distance from any line to a point
def getdistance(edge, line):
    # vectors A, B: points of the line, P: edge
    P = np.array(edge)
    A = np.array(line[0])
    B = np.array(line[1])

    AB = B - A
    AP = P - A

    AB_len_sq = np.dot(AB, AB)

    if AB_len_sq == 0:
        return np.linalg.norm(AP)

    t = np.dot(AP, AB) / AB_len_sq
    t = np.clip(t, 0.0, 1.0)

    C = A + t * AB

    return np.linalg.norm(P - C)

# get all the edges of all polygons
def getpolygonedges(polys):
    erg = []
    for poly in polys:
        for edge in poly:
            erg.append(edge)
    return list(set(erg))

# get all lines by the polygon sides
def getpolylines(polys):
    erg = []
    for poly in polys:
        for i in range(len(poly)):
            line = (poly[i], poly[(i+1)%len(poly)])
            erg.append(line)
    return erg

# get all the points from all lines in a list
def getlineedges(lines):
    erg = []
    for line in lines:
        erg.append(line[0])
        erg.append(line[1])
    return list(set(erg))

###### Cases #######
## 1. polygon edges, line
## 2. line edges, polygon lines

if __name__ == '__main__':
    linecoords, polygons = readfileinput(f'testfiles/hund01.txt')

    # polyedges ?= line
    polyedges = getpolygonedges(polygons)
    distances = []
    for edge in polyedges:
        for line in linecoords:
            distances.append(getdistance(edge, line))

    # polylines ?= lineedges
    lineedges = getlineedges(linecoords)
    polylines = getpolylines(polygons)
    for edge in lineedges:
        for polyline in polylines:
            distances.append(getdistance(edge, polyline))

    mindistance = int(min(distances)*100)/100 # round down on 2 decimals
    # rounding up would make wuffi fall in water

    print("Die maximale Leinenlänge für Wuffi ist:", mindistance, "Meter", "\n")