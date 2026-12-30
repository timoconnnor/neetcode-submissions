"""
"5#Hello5#World"
"""
class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for s in strs:
            length = str(len(s))
            res += length + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        res = []

        l, r = 0, 1

        while l < len(s) - 1:
            while s[r] != "#":
                r += 1
            length = int(s[l:r])
            res.append(s[r+1:r+1+length])
            l = r + 1 + length
            r = r + 1 + length
        return res



