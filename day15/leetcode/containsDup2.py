import sys

nums = [1,2,3,1]
k = 3
target = {}
for i in range(len(nums)) :
    complement = k + i
    if nums[i] in target and i <= target[nums[i]]  :
        sys.exit("True")
    target[nums[i]] = complement