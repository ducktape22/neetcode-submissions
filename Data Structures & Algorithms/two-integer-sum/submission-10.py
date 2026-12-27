class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # GOAL: return [i,j] for: (nums[i] + nums[j] == target) and (i!=j)
        #   i = old index
        #   j = current index
        #   let nums[i] = x and nums[j] = y
        #   then x + y = target
        #   create dict d={}
        #
        #   take x, find y = target - x
        #   if y seen already:
        #       find i = d[y]
        #       return [i,j]
        #   else:
        #       add y to dict d={}, s.t. d[x] = j

        d = {}
        for j in range(len(nums)):
            x = nums[j]
            y = target - x
            
            if y in d:
                i = d[y]
                return [i,j]

            else:
                d[x] = j