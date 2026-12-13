import sys

s = "egae"
t = "adda"

pair = {}
for i in range(len(s)) :
    if s[i] in pair and pair[s[i]] != t[i] :
        sys.exit("FALSE")
    if s[i] not in pair :
        if t[i] not in pair.values() :
            pair[s[i]] = t[i]
        else :
            sys.exit("FALSE")
 

print("TRUE")