"""
nums = [2,20,4,10,3,4,5]
output = 4



longest = 0
length = 0

n = 2, 

"""

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        longest = 0

        for n in numsSet:
            length = 0
            
            if (n-1) not in numsSet:
                while n in numsSet:
                    length += 1
                    n += 1
                longest = max(length, longest)    
        return longest



    