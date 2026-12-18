nums = [1,2,3]
k = 3
total = 0
ans = 0
d = {}
d[0] = 1
for i in nums :
    total += i
    lookUp = total - k
    if lookUp in d :
        ans += d[lookUp] 
    if total in d :
        d[total] += 1 
    else :
        d[total] = 1
print(ans)