#part 1
f = open("input.txt", "r")
input = f.readlines()

coords = {}
for line in input.copy():
    if "is at" in line:
        key = line.split("is at")[0].strip()
        values_str = line.split("is at")[1].strip()
        values = values_str.split(",")
        #print(key)
        #print(values)
        coords[key] = values
        input.remove(line)

print(coords)
print(input)

while "SHOVEL" not in coords:
    for line in input.copy():
        if "is between" in line:
            temp = line.split("is between")[1].split("and")
            key = line.split("is between")[0].strip()
            points = (temp[0].strip(), temp[1].strip())
            print(points)
            if points[0] in coords and points[1] in coords:
                coords[key] = ((int(coords[points[0]][0]) + int(coords[points[1]][0])) // 2, (int(coords[points[0]][1]) + int(coords[points[1]][1])) // 2)
                input.remove(line)
        if "is" in line and "from" in line:
            key = line.split("is")[0].strip()
            temp = line.split("is")[1].split("from")
            offset = [int(value) for value in temp[0].strip().split(",")]
            point = temp[1].strip()
            if point in coords:
                coords[key] = (int(coords[point][0]) + offset[0], int(coords[point][1]) + offset[1])
                input.remove(line)

print(coords)

#part 2

print("actually ne da se mi")