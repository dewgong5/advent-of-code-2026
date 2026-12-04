from collections import Counter
def solve(arr: list[int]):
    count = list(tuple(Counter(arr).items()))
    count.sort(key=lambda x: x[1], reverse=True)
    if len(count) < 3: return -1
    n = len(count)-1
    
    return (count[0][0] * count[1][0] * count[2][0], count[n][0] * count[n-1][0] * count[n-2][0])

with open("d1.txt", "r", encoding="utf-8") as file:
    arr = []
    for l in file:
        arr.append(int(l.strip()))
    res = solve(arr)
    print("day 1 answers \n" + "part a: " + str(res[0]) + "\n" + "part b: " + str(res[1]))


