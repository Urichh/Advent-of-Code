#part 1
f = open("input.txt", "r")
input = f.readline()

def part1(input):
    data = "roygbv" * 939 * 6
    res1 = 0
    for char in input:
        poz = data.find(char)
        if poz == 0: poz = 6
        data = data[poz:]
        res1 += poz

    return res1

print(part1(input))

#part 2
farbe = "roygbv"
input = list(input)
cur = "r"
res2 = 0

def distance(cur, bmk):
    return (farbe.index(bmk) - farbe.index(cur) - 1) % 6 + 1 #mal buls kot u part 1 lol

while input:
    bmk = input[0]
    max_dist = distance(cur, bmk)

    for farba in input[1:]:
        farba_dist = distance(cur, farba)
        if farba_dist > max_dist:
            bmk = farba
            max_dist = farba_dist

    res2 += max_dist
    cur = bmk
    input.remove(bmk)

print(res2)