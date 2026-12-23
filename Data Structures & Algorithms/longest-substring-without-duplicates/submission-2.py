class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxi = 0
        curr = ""
        
        for c in s:
            if c in curr:
                curr = curr[curr.index(c) + 1:]
            
            curr += c
            maxi = max(maxi, len(curr))
            
        return maxi
