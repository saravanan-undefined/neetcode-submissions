class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, lgt = 0, len(s)
        maxm = 0
        count = {}

        for r in range(lgt):
            count[s[r]] = count.get(s[r], 0) + 1

            while (r - l + 1) - max(count.values()) > k:
                count[s[l]] -= 1
                l += 1

            maxm = max(maxm, r - l + 1)

        return maxm