class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for word in strs:
            encoded.append(str(len(word)) + "#" + word)

        return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        decoded = []

        i = 0
        while i<len(s):
            j = s.index("#", i)
            length = int(s[i:j])

            i = j+1
            decoded.append(s[i:i+length])
                
            i+=length
        
        return decoded
            