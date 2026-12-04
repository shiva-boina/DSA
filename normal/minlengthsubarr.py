# Find the minimum length of a contiguous subarray whose sum is greater than or equal to 7.
arr = [2, 1, 5, 2, 3, 2]
target = 7
left=0
current_sum=0
min_length=float('inf')
for right in range(len(arr)):
    current_sum+=arr[right]
    while current_sum>=target:
        min_length=min(min_length,right-left+1)
        # print("min_len",min_length)
        current_sum-=arr[left]
        left+=1
if min_length==float('inf'):
    print(0)
else:print(min_length)
    
