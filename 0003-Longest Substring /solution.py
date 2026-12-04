class Solution(object):
    def lengthOfLongestSubstring(self, s):
        seen={}
        left = 0
        max_length = 0

        for right in range(len(s)):
            char = s[right]
            if char in seen and seen[char] >= left:
                left = seen[char]+1
