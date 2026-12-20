# data = [10, 20, 30, 40, 50]
# searchData = 30

# data = [5, 15, 25, 35, 45, 55, 65]
# searchData = 60

# data = [7, 14, 21, 28, 35, 42, 49, 56]
# searchData = 42

# data = [3, 6, 9, 12, 15, 18, 21, 24, 27, 30]
# searchData = 10

data = [100, 200, 300, 400, 500, 600, 700, 800, 900]
searchData = 700

n = len(data)
i = 0

while i < n and data[i] != searchData:
    i += 1
    
if i < n:
    print(f"Data {searchData} found at index {i}")
else:
    print(f"Data {searchData} not found")