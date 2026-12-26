class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
     # array called nums, rtn boolean if any values appears twice, if not false
     # input is nums, result is a boolean
     # i can assume that id use a hash set since elements are unique 
     # i could also sort, and use a hash map and if the count of any letter is > 1 retrn true

     countN = {}

     for num in nums:
        if num in countN:
            countN[num] += 1
        else:
            countN[num] = 1

        if countN[num] > 1:
            return True

     return False

    

