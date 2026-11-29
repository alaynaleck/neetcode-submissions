class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        suggested = []
        products.sort()
        left, right = 0, len(products) - 1

        for index in range(len(searchWord)):

            target = searchWord[index]

            # Find the leftmost product with a letter 
            # that matches the one in the searchword for a given index
            left = self.findFirstOccurance(products, left, right, index, target)

            # No more matching search results found
            if left == -1:
                break

            # Find the last occurance for the matching search term
            right = self.findLastOccurance(products, left, right, index, target)
            
            # Whichever is smaller: match limit or number of matching results
            end = min(left + 3, right + 1)
            suggested.append(products[left:end])

            index += 1
        
        while len(suggested) < len(searchWord):
            suggested.append([])
        return suggested

    def findFirstOccurance(self, products, left, right, index, target):
            if left > right:
                return -1    

            while left < right:
                mid = left + (right - left) // 2
                word = products[mid]
                if index < len(word) and word[index] >= target:
                    right = mid
                else:
                    left = mid + 1
                    
            word = products[left]
            return left if len(word) > index and word[index] == target else -1

    def findLastOccurance(self, products, left, right, index, target):
        if left > right:
                return -1   

        while left < right:
            mid = left + (right - left + 1) // 2
            word = products[mid]
            if index >= len(word) or word[index] <= target:
                left = mid
            else:
                right = mid - 1

        word = products[left]
        return left if len(word) > index and word[index] == target else -1
            
            