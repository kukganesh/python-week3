s = "abba"
left = 0
seen = set()
m = 0
for right in range(len(s)) :
    while s[right] in seen :
        seen.remove(s[left])
        left += 1
    seen.add(s[right])
    m = max(m, right - left + 1)
print(m)