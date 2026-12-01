class Solution:
    def longestPalindrome(self, s: str) -> str:
        """
        imagine each letter starts as a palindrome
        expand from center for each one
        imagine each letter as an even or an odd
        how do we determine whether one is an even or an odd? 
        """
        n = len(s)
        longestPalindromeLen = 0
        longestPalindromeIndex = 0

        def findPalindrome(left, right):
            nonlocal longestPalindromeLen
            nonlocal longestPalindromeIndex
            while left >= 0 and right < n and s[left] == s[right]:
                if right - left + 1 > longestPalindromeLen:
                    longestPalindromeLen = right - left + 1
                    longestPalindromeIndex = left
                left -= 1
                right += 1
            return

        for i in range(len(s)):

            findPalindrome(i, i)
            findPalindrome(i, i+1)
        
        
        return s[longestPalindromeIndex:longestPalindromeIndex + longestPalindromeLen]
