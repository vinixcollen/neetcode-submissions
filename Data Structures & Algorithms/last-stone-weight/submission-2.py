class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        while len(stones) >= 2:
            stones.sort()
            largest = len(stones) - 1
            second = len(stones) - 2
            if stones[largest] > stones[second]:
                remaining = stones[largest] - stones[second]
                stones.append(remaining)
            stones.pop(largest)
            stones.pop(second)
            
        if stones:
            return stones[0]
        else:
            return 0
            


