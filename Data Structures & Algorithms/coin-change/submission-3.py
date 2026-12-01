class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort()
        amounts = { 0 : 0 }

        def makeChange(amount):
            if amount in amounts:
                return amounts[amount]
            minCoins = float("inf")
            for coin in coins:
                if amount < coin:
                    break
                minCoins = min(minCoins, 1 + makeChange(amount - coin))         
            amounts[amount] = minCoins
            return minCoins
        
        minCoins = makeChange(amount)
        return -1 if minCoins == float('inf') else minCoins
            
            