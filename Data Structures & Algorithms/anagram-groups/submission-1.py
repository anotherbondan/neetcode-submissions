class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)
        for word in strs:
            temp = [0]*26
            for c in word:
                charOrd = ord(c) - ord('a')
                temp[charOrd] += 1
            result[tuple(temp)].append(word)
        return [j for j in result.values()]
