nums = [1,2,3]
k = 3
p = 0
count = 0
d = {}
d[0] = 1
for i in nums :
            p += i
            lookUp = p - k
            if lookUp in d :
                count += d[lookUp]
            if p in d :
                d[p] += 1
            else :
                d[p] = 1

print(count)