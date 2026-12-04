arr = [3, 5, 2, 6, 4]
prefix_sum=0
for i in range(len(arr)):
    prefix_sum+=arr[i]
    arr[i]=prefix_sum
print(arr)