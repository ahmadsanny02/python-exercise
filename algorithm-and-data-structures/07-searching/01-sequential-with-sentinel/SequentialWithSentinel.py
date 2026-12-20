# data = [22, 34, 46, 58, 70]
# searchData = 46

# data = [7, 14, 21, 28, 35, 42]
# searchData = 15

# data = [12, 24, 36, 48, 60, 72, 84, 96]
# searchData = 72

# data = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
# searchData = 30

data = [99, 88, 77, 66, 55, 44, 33, 22, 11]
searchData = 50

n = len(data)

data.append(searchData)

i = 0

while data[i] != searchData:
    i += 1

data.pop()

if i < n:
    print(f"Data {searchData} found at index {i}")
else:
    print(f"Data {searchData} not found")