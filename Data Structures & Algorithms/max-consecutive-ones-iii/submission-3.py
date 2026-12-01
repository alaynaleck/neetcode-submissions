class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        longest = 0
        """
        Track flips
        Use two pointers
        and while flips is less than k, expand to the right and increment 
        if flips is greater than k, we're going to keep moving the left until flips = k, decrementing
        """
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
                