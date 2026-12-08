class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        result = []
        if k == 0: return result
        n = len(nums)
        freq = [[] for _ in range(n+1)]
        temp = {}
        for num in nums:
            temp[num] = temp.get(num, 0) + 1

        for num,cnt in temp.items():
            freq[cnt].append(num)

        for i in range(n, -1, -1):
            for num in freq[i]:
                if len(result) == k:
                    return result
                result.append(num)
        return result


