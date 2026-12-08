class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "#" + s

        print(encoded)
        return encoded

    def decode(self, s: str) -> List[str]:
        i = 0
        decode = []
        num = ""
        length = 0

        while i < len(s):
            if s[i] == "#":
                length = int(num)
                i += 1
                if length == 0:
                    decode.append("")
                else: 
                    decode.append(s[i:i+length])
                    i+=length
                num = ""
                length = 0
            else:
                num += s[i]
                i+=1

        return decode
            

