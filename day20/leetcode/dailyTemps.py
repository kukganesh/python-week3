temperatures = [73,74,75,71,69,72,76,73]
ans = [0] * len(temperatures)
for i in range(len(temperatures)) :
    for j in range(i+1,len(temperatures)) :
        if temperatures[i] < temperatures[j] :
            print(temperatures[i], temperatures[j], i, j)
            ans[i] = j-i
            break
print(ans)

class Solution(object):
    def dailyTemperatures(self, temperatures):
        ans = [0] * len(temperatures)
        WL = []

        for i in range(len(temperatures)) :
            while WL and temperatures[i] > temperatures[WL[-1]] :
                prev = WL.pop()
                ans[prev] = i - prev    
            WL.append(i)
        return ans