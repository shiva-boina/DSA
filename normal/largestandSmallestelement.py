nums = [12, 45, 7, 89, 34]
largest=nums[0]
smallest=nums[0]
for i in range(1,len(nums)):
    if nums[i]>largest:
        largest=nums[i]
    elif nums[i]<smallest:
        smallest=nums[i]
print(smallest,largest)