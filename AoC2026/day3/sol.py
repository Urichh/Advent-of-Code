#part 1
f = open("input.txt", "r")
map_array = f.readlines()

verteces = []
for line_idx in range(len(map_array)):
    for char_idx in range(len(map_array[line_idx])):
        if map_array[line_idx][char_idx] == "#":
            verteces.append((line_idx, char_idx))

#print(verteces)

res1 = 0
for i in range(len(verteces)):
    for j in range(i + 1, len(verteces)):
        if verteces[i][0] == verteces[j][0]:
            dist_x = verteces[j][1] - verteces[i][1]

            if ((verteces[i][0] + dist_x, verteces[i][1]) in verteces and (verteces[i][0] + dist_x, verteces[i][1] + dist_x) in verteces):
                res1 += 1

print(res1)

#part2
res2 = 0
for i in range(len(verteces)):
    for j in range(i + 1, len(verteces)):
        dist_y = verteces[j][0] - verteces[i][0]
        dist_x = verteces[j][1] - verteces[i][1]
        bula1 = (verteces[j][0] - dist_x, verteces[j][1] + dist_y)
        bula2 = (verteces[i][0] - dist_x, verteces[i][1] + dist_y)
        if bula1 in verteces and bula2 in verteces:
            res2 += 1

print(res2)