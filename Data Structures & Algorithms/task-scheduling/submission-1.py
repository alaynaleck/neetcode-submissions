import heapq
from collections import deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        """
        identical tasks must be separated by at least n cycles
        return the min number of cycles to complete all tasks

        count all occurances for a given freq. then we could make it a priority queue where the max task goes first. 

        while either the heap exists or there are tasks in the cooldown
        - increment time by 1
        - if heap exists, pop the top
            - check if its freq is greater than 0
            - if freq > 0, add it to the list of cooldown tasks
        - if cooldown tasks exists
        - for all cooldown tasks 
        - 1. decrement cooldown time by 1
        - if cooldown time = 0, add it back to the heap
        """

        cooldown = deque()
        availableTasks = []
        cycles = 0

        counts = {}
        for task in tasks:
            counts[task] = counts.get(task, 0) + 1
        
        for task, count in counts.items():
            heapq.heappush(availableTasks, (-count, task))
        
        while availableTasks or cooldown:
            cycles += 1
            
            if availableTasks:
                count, task = heapq.heappop(availableTasks)
                count += 1
                if count < 0:
                    cooldown.append((task, count, n + cycles))
            else:
                cycles = cooldown[0][-1]
            
            if cooldown and cooldown[0][-1] == cycles:
                task, count, cycles = cooldown.popleft()
                heapq.heappush(availableTasks, (count, task))

        return cycles

    
