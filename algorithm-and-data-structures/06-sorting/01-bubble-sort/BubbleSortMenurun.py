# data = [34, 67, 23, 89, 56, 78, 12]
# data = [100, 90, 80, 70, 60, 50, 40]
# data = [55, 55, 55, 55, 55, 55, 55]
# data = [22, 35, 47, 58, 69, 80, 92]
data = [-5, 17, -3, 8, 0, -12, 4]

n = len(data)

for i in range (n - 1):
    swapped = False
    for j in range(n - i - 1):
        if data[j] < data[j + 1]:
            data[j], data[j + 1] = data[j + 1], data[j]
            
            swapped = True
            
    if (swapped == False):
        break
print(data)