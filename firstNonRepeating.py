a = "ababcdc"

seen ={}

for char in a:
    if(!seen[char]):
        seen[char] = -1

print(seen)
