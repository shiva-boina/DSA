#821 Shortest distance a charcter
s = "loveleetcode"
c = "e"
index_c=[]
for i in range(len(s)):
    if s[i]==c:
        index_c.append(i)
# print(index_c)
answer=[]
for i in range(len(s)):
    sortest_distance=float('inf')
    for j in index_c:
            diff=abs(i-j)
            sortest_distance=min(sortest_distance,diff)
    answer.append(sortest_distance)
print(answer)

            