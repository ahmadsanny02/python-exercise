# data = [29, 20, 73, 34, 64, 14, 59]
# data = [8, 4, 3, 7, 6, 2, 5, 1]
# data = [45, 22, 12, 33, 67, 89, 41, 56, 23]
# data = [5, 9, 1, 3, 7, 4, 6, 2, 8]
data = [21, 55, 39, 12, 19, 43, 31, 74, 58]

n = len(data)

for i in range(1, n):
    y = data[i]
    j = i - 1
    swapped = False
    while j >= 0 and not swapped:
        if y < data[j]:
            data[j + 1] = data[j]
            j -= 1
        else:
            swapped = True
    data[j + 1] = y
print(f"Insertion sort: {data}")