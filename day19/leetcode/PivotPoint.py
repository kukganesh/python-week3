nums = [1,7,3,6,5,6]
prefix = [0]
suffix = [0]
s = sum(nums)
k = len(nums) 
for i in range(1,len(nums)) :
    prefix.append(nums[i-1] + prefix[-1])
print(prefix) 
for i in range(len(nums)) :
    if s-prefix[i]-nums[i] == prefix[i] :
        exit(f"{i}")
exit("-1")