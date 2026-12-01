class Solution:
    def rob(self, nums: List[int]) -> int:

        robCurrentHouse = 0
        skipCurrentHouse = 0
        currentRob = 0

        for num in nums:
            currentRob = max(robCurrentHouse + num, skipCurrentHouse)
            robCurrentHouse = skipCurrentHouse
            skipCurrentHouse = currentRob

        return currentRob