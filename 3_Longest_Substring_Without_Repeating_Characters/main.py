class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        max_length = 0

        checked_chars = set()
        for right in range(len(s)):
            while s[right] in checked_chars:
                checked_chars.remove(s[left])
                left += 1

            checked_chars.add(s[right])
            max_length = max(max_length, right - left + 1)

        return max_length
