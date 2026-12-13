nums = [1,1,1,2,2,3]
k = 2

counts = {}
for i in nums :
    if i in counts :
        counts[i] += 1
    else :
        counts[i] = 1

s = sorted(counts, key=counts.get, reverse=True)
print(s[:k])