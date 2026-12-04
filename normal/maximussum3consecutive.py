# Maximum Sum of 3 Consecutive Elements
# arr = [2, 1, 5, 1, 3, 2]
# k = 3
def maximumsum(arr,k):
    i=0
    max_sum=0
    while len(arr[i:i+k])==k:
        current_sum=sum(arr[i:i+k:1])
        if current_sum>max_sum:
            max_sum=current_sum
        i+=1
    return max_sum
print(maximumsum([2, 4, 6, 8, 10],3))