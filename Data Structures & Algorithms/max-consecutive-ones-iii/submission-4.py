class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        longest = 0
        flips = 0
        left, right = 0, 0
        
        for right in range(len(nums)):
            if nums[right] == 0:
                flips += 1
            while flips > k:
                if nums[left] == 0:
                    flips -= 1
                left += 1
            longest = max(longest, right - left + 1)

        return longest
                