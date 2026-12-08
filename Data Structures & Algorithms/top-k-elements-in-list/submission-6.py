class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        freq = [[] for _ in range(n+1)]
        
        temp = {}
        for num in nums:
            temp[num] = temp.get(num, 0) + 1
        
        for num,cnt in temp.items():
            freq[cnt].append(num)

        result = []
        for i in range(n, 0, -1):
            for num in freq[i]:
                result.append(num)
                if len(result) == k:
                    return result

        return result
