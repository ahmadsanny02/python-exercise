# data = [10, 20, 30, 40, 50, 60, 70, 80]
# searchData = 50

# data = [5, 15, 25, 35, 45, 55, 65, 75, 85, 95]
# searchData = 85

# data = [100, 200, 300, 400, 500, 600, 700, 800, 900]
# searchData = 300

# data = [12, 24, 36, 48, 60, 72, 84, 96, 108, 120]
# searchData = 72

data = [3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45]
searchData = 15

l = 0
r = len(data) - 1
c = (l + r) // 2

while l <= r  and data[c] != searchData:
    if data[c] > searchData:
        r = c - 1
    elif data[c] < searchData:
        l = c + 1
        
    c = (l + r) // 2

if data[c] == searchData:
    print(f"Data {searchData} found at index {c}")
else:
    print(f"Data {searchData} not found")