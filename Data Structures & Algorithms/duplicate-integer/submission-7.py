class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = set() # making empty set
        for item in nums: # for all items in the list "nums"
            if item in s: # checks if item is in the set
                return True # if yes return True!
            else:
                s.add(item) # if not add to the set
            
        return False # if all items unique then False
