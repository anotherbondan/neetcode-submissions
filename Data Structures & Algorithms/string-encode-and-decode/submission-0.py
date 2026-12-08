class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""

        for s in strs:
            temp = ""

            for c in s:
                temp += str(ord(c) + ord("#")) + "."

            encoded += temp + ";"

        return encoded

    def decode(self, s: str) -> List[str]:
        if not s:
            return []

        decoded = []
        temp = s[:-1].split(";")

        for part in temp:
            if not part:
                decoded.append("")
                continue

            word = part[:-1].split(".")
            newWord = ""

            for c in word:
                newWord += chr(int(c) - ord("#"))

            decoded.append(newWord)

        return decoded