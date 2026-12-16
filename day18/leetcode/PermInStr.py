from sys import exit

s1 = "ad"
s2 = "da"
if len(s1) > len(s2) :
    exit("False")

target = {}
for ch in s1 :
    if ch in target :
        target[ch] += 1
    else :
        target[ch] = 1

goal = {}
k = len(s1)
for ch in s2[:k] :
    if ch in goal :
        goal[ch] += 1
    else :
        goal[ch] = 1
if target == goal :
    exit("True")
left = 0
for ch in s2[k:] :
    if goal[s2[left]] == 1 :
        del goal[s2[left]]
    else :
        goal[s2[left]] -= 1
    left += 1
    if ch in goal :
        goal[ch] += 1
    else :
        goal[ch] = 1
    if target == goal :
        exit("True")
exit("False")