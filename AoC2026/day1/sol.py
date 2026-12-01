#part 1

f = open("input.txt", "r")
input = f.readlines()
jebesString = [int(line) for line in input]

res = {}
for i in jebesString:
    res[int(i)] = jebesString.count(int(i))
#print(res)

res2 = []
for j in range(3):
    max_value = max(res.values())
    for i in res.keys():
        if res[i] == max_value:
            value = i

    #print(value)
    res2.append(value)
    del res[value]

#print(res2)
res3 = res2[0] * res2[1] * res2[2]
print(res3)

#part 2
#just replace "max" with "min" lol (max_value = min(res.values()))

f = open("input.txt", "r")
input = f.readlines()
jebesString = [int(line) for line in input]

res = {}
for i in jebesString:
    res[int(i)] = jebesString.count(int(i))
#print(res)

res2 = []
for j in range(3):
    max_value = min(res.values())
    for i in res.keys():
        if res[i] == max_value:
            value = i

    #print(value)
    res2.append(value)
    del res[value]

#print(res2)
res3 = res2[0] * res2[1] * res2[2]
print(res3)