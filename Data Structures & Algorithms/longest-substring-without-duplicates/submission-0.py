class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, lgt = 0, len(s)
        charSet = set()
        maxm = 0
    
        for r in range(lgt):
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1
            charSet.add(s[r])
            maxm = max(maxm, r - l + 1)

        return maxm