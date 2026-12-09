nums=[4,3,4,1,2,3]
nums.sort(reverse=True)
third_largest=nums[0]
count=1
for i in range(1,len(nums)):
    if nums[i]<third_largest:
        count+=1
        third_largest=nums[i]
        if count==3:
            print(third_largest)
            break
if count!=3:
    print(nums[0])