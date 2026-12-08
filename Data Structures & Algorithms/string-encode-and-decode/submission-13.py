class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for word in strs:
            encoded += str(len(word)) + "#" + word

        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []

        i = 0
        num = ""

        while i<len(s):
            if s[i] == "#": 
                i+=1
            else:
                num += s[i]
                i+=1
                continue

            length = int(num)

            if length == 0:
                decoded.append("")
            else:
                decoded.append(s[i:i+length])
                
            i+=length
            num=""
        
        return decoded
            