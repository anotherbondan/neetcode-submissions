from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = Counter(nums)
        min_n = min(list(freq.values()))
        max_n = max(list(freq.values()))
        buckets = [[] for _ in range(max_n-min_n+1)]
        result = []

        for num , frequency in freq.items():
            buckets[frequency-min_n].append(num)

        for i in range(len(buckets)-1,-1,-1):
            bucket = buckets[i]
            for val in bucket:
                result.append(val)
                if len(result) == k:
                    return result

        return result


        



        

        
        


