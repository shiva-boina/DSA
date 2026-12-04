def lengthOfLongestSubstring(s):
        max_repeat=0
        for i in range(0,len(s)):
            ss=s[i]
            j=i+1
            while j<len(s):
                if s[j] not in ss:
                    ss+=s[j]
                else:
                    break
                j+=1
            max_repeat=max(max_repeat,len(ss))
        return max_repeat
print(lengthOfLongestSubstring('abcabbcba'))