nums = [4,2,0]
prefix=[nums[0]]
for i in range(1,len(nums)):
    prefix.append(prefix[-1]+nums[i])
# print(prefix)
min_diff=float('inf')
diff=min_diff
min_index=float('inf')
for i in range(len(prefix)):
    if len(prefix)-1==i:
        left=prefix[i]//(i+1)
        right=0
    else:
        left=prefix[i]//(i+1)
        right=(prefix[-1]-prefix[i])//(len(prefix)-1-i)
    # print(left,right)
    diff=abs(left-right)
    # print(diff)
    if diff<min_diff:
        min_diff=diff
        min_index=i
print(min_index)