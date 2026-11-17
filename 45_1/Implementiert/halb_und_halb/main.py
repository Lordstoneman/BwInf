import math

def readfile(filename:str):
    with open(filename, 'r') as f:
        radius = int(f.readline())
        count_first_sort = int(f.readline())
        poly_first_sort = []
        for i in range(count_first_sort):
            line = f.readline().split()
            poly = []
            for j in range(int(line[0])):
                poly.append((float(line[2*j+1]), float(line[2*j+2])))
            poly_first_sort.append(poly)
        
        count_second_sort = int(f.readline())
        poly_second_sort = []
        for i in range(count_second_sort):
            line = f.readline().split()
            poly = []
            for j in range(int(line[0])):
                poly.append((float(line[2*j+1]), float(line[2*j+2])))
            poly_second_sort.append(poly)
    return poly_first_sort, poly_second_sort

def find_middle_line(polys1, polys2):
    angles = []
    for poly in polys1:
        for point in poly:
            angles.append((math.atan2(point[0], point[1]), 1))
    for poly in polys2:
        for point in poly:
            angles.append((math.atan2(point[0], point[1]), 2))
    sorted_angles = sorted(angles, key=lambda x:x[0])
    
    max_angle_first = None
    min_angle_first = None
    max_angle_second = None
    min_angle_second = None
    last_point = (None,None)
    for angle, this_type in sorted_angles:
        if last_point[1] == 1 and this_type == 2:
            if max_angle_first is not None or min_angle_second is not None:
                return None
            max_angle_first = last_point[0]
            min_angle_second = angle
        if last_point[1] == 2 and this_type == 1:
            if max_angle_second is not None or min_angle_first is not None:
                return None
            max_angle_second = last_point[0]
            min_angle_first = angle
        last_point = angle, this_type

    max_angle_first += 2*math.pi if max_angle_first < 0 else 0
    min_angle_first += 2*math.pi if min_angle_first < 0 else 0
    max_angle_second += 2*math.pi if max_angle_second < 0 else 0
    min_angle_second += 2*math.pi if min_angle_second < 0 else 0

    if max_angle_first - min_angle_first <= math.pi and max_angle_second - min_angle_second <= math.pi:
        return max_angle_first
    return None

if __name__ == "__main__":
    filename = "testfiles/halb07.txt"
    polys1, polys2 = readfile(filename)
    # print(polys1, polys2)

    angle = find_middle_line(polys1, polys2)
    if angle is not None:
        print("Cut the pizza at the angle:", angle*180/math.pi, "degrees, or at the line y =", math.tan(angle), "* x.")
    else:
        print("No cut found!")
