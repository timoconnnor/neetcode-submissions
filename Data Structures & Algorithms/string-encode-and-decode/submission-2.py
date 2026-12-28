"""
Input: strs = ["Hello","World"]
5#Hello5#World"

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
        i = 0
        j = 0

        while i < len(s):
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            res.append(s[j+1:j+1+length])
            i = j + 1 + length
            j = j + 1 + length
        return res

       
            

