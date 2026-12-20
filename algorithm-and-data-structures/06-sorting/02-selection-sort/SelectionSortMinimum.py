# data = [47, 22, 34, 18, 56, 43, 15]
# data = [3, 1, 4, 1, 5, 9, 2, 6, 5]
# data = [21, 11, 48, 34, 19, 27, 33]
# data = [8, 5, 2, 9, 5, 6, 3, 7, 4, 5]
data = [30, 20, 50, 40, 10, 60, 70]

n = len(data)

for i in range(n - 1):
    imin = i
    for j in range(i + 1,  n):
        if data[j] < data[imin]:
            imin = j
    temp = data[i]
    data[i] = data[imin] 
    data[imin] = temp
print(f"Selection sort minimum: {data}")