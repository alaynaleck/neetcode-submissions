class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        """
        Understand:
        For each letter in the search word, append the words with the matching prefix in order (up to three). for letters that contain no matches, append an empty array for each one.
        Match:
        - B+ Tree where values are sorted by key, in this case spelling and we go through each bucket, which allows us to do a range sort. traversing the tree should be like binary search
        Plan:
        - sort the words lexicographically
        - for each letter in the searchWord, perform a binary search for the lower bound (left and right)
        - track indexes to make sure we're in the right order of the word
        - we could land on ca but a could start earlier and we're looking for first in lexicographical order
        - if we don't find, we append [], so after loop ends we check if left == searchWord[index] if it is, we're going to append up to the right or three
        """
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
            
            