# data = [34, 19, 42, 17, 23, 28]
# data = [5, 1, 8, 3, 2, 6, 4, 7]
# data = [55, 67, 12, 95, 32, 45, 78]
# data = [21, 43, 11, 89, 54, 36, 20, 72]
data = [9, 14, 3, 7, 21, 5, 18]

n = len(data)

for i in range(n - 1):
    imax = 0
    for j in range(n - i - 1):
        if data[j + 1] > data[imax]:
            imax = j + 1
    temp = data[n - i - 1]
    data[n - i - 1] = data[imax] 
    data[imax] = temp
print(f"Selection sort maksimum: {data}")