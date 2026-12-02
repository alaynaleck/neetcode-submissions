class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxProduct = nums[0]
        greatestProduct = nums[0]
        leastProduct = nums[0]
        for i in range(1, len(nums)):
            num = nums[i]
            currentGreatest = greatestProduct
            greatestProduct = max(currentGreatest * num, leastProduct * num, num)
            leastProduct = min(currentGreatest * num, leastProduct * num, num)
            maxProduct = max(greatestProduct, maxProduct)
        return maxProduct