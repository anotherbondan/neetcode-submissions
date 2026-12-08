class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        temp = defaultdict(list)
        for word in strs:
            alpha = [0] * 26
            for c in word:
                alpha[ord(c) - ord('a')] += 1
            temp[tuple(alpha)].append(word)

        return list(temp.values()) 