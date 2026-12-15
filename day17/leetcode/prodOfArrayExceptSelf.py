nums = [1,2,3,4]
suffix = [1]
add = [1]
for i in range(1,len(nums)) :
    add.append(add[-1]*nums[i-1])
print(add)
n = len(nums)
for i in range(1,len(nums)) :
    print(nums[i], nums[n-i], suffix)
    suffix.append(suffix[-1]*nums[n-i])
suffix.reverse()
print(suffix)
for i in range(len(nums)) :
    add[i] *= suffix[i]
print(add)