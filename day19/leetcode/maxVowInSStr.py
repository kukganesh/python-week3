s = "aeiou"
k = 2
vowels = set("aeiou")
count = 0
for i in s[:k]:
    if i in vowels :
        count += 1
maxV = count
left = 0
for right in range(k,len(s)) :
    if s[left] in vowels :
        count -= 1
    left += 1
    if s[right] in vowels :
        count += 1
    maxV = max(count, maxV)
print(maxV)