class Solution:
        
    # L = nums
    # N = len(nums)
    # output = []

    # make red and blue:
    # red =  [ 1, L[0], L[0] * L[1], ... , L[0] * ... * L[N-1] ] # N elements
    # blue = [ L[1] * L[2] * ... * L[N-1], L[2] * ... * L[N-1], ..., L[N-1], 1 ] # N elements

    # for i in range(N):
    #   f = red[i] * blue[i]
    #   output.append(f)
    # return output
#######################################################################################################

    # Make red and blue:

    # red = [1] * N
    # for i in range(N):
    #   red[i+1] = red[i] * L[i]
    #
    # blue = [1] * N
    # for i in range(N-1, 0, -1):
    #   blue[i+1] = blue[i] * L[i]

########################################################################################################

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        L = nums
        N = len(nums)
        output = []

        # Make red and blue:
        red = [1] * N
        for i in range(N-1):
            red[i+1] = red[i] * L[i]
        
        blue = [1] * N
        for i in range(N-1, 0, -1):
            blue[i-1] = blue[i] * L[i]

        for i in range(N):
          f = red[i] * blue[i]
          output.append(f)

        return output


