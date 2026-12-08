class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        most = [[] for _ in range(len(nums)+1)]
        for i in nums:
            count[i] = count.get(i, 0) + 1
        for num, cnt in count.items():
            most[cnt].append(num)
        
        result = []
        for freq in range(len(most)-1, 0, -1):
            for i in most[freq]:
                result.append(i)
                if len(result) == k:
                    return result
    
        return result