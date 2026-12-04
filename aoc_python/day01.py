with open("./inputs/day01.txt") as f:
    content = f.readlines()

tab = [0] * 1000
nb = [(0, 0)] * 3
MAX = 1000
SIZE = 3

for i in content:
    tab[int(i)] += 1

for i in range(MAX):
    for j in range(SIZE):
        if tab[i] > nb[j][0]:
            nb.insert(j, (tab[i], i))
            nb.pop()
            break

res = nb[0][1]
for i in range(1, SIZE):
    res *= nb[i][1]
print(res)
