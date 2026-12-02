class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        maxSubstringLength = 0
        left = 0
        maxFreq = 0

        for right in range(len(s)):
            letter = s[right]
            counts[letter] = counts.get(letter, 0) + 1
            maxFreq = max(maxFreq, counts[letter])

            while (right - left + 1) - maxFreq > k:
                counts[s[left]] -= 1
                left += 1

            maxSubstringLength = max(maxSubstringLength, right - left + 1)
        return maxSubstringLength

            

            
            

        