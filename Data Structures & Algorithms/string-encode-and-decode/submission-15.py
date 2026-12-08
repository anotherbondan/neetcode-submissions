class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []

        for word in strs:
            encoded.append(str(len(word)) + "#" + word)

        return "".join(encoded)


    def decode(self, s: str) -> List[str]:
        decoded = []
        n = len(s)
        i = 0

        while i<n:
            j = s.index("#", i)
            length = int(s[i:j])
            i = j+1
            word = s[i:i+length]
            decoded.append(word)
            i+=length
        return decoded
        