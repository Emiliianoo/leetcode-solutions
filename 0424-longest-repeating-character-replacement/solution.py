class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        window = {}
        res = 0

        maxf = 0
        l = 0
        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c, 0)
            maxf = max(maxf, window[c])

            while (r - l + 1) - maxf > k:
                window[s[l]] -= 1
                l += 1
            
            res = max(res, r - l + 1)
        
        return res