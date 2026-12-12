class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-x for x in stones]
        heapq.heapify(stones)
        
        while len(stones) > 1:
            rem = -heapq.heappop(stones) - -heapq.heappop(stones)
            if rem:
                heapq.heappush(stones, -rem)
            
        if stones:
            return -stones[0]
        else:
            return 0

            

        