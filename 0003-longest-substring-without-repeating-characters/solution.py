class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        b=0
        for i in range(len(s)):
            a=set()
            c=0
            for j in range(i,len(s)):
                a.add(s[j])
                c+=1
                if c!= len(a):
                    break
                b=max(c,b)
        return b
