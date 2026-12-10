nums=[1,2,4,6]
operations=[[1,3],[4,7],[6,1]]
pos = {}
for i in range(len(nums)):
    pos[nums[i]] = i
for i, j in operations:
    x = pos[i]
    nums[x] = j
    pos[j] = x
print(nums)
