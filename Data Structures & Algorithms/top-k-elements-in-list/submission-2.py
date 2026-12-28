class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    #
    #   create dict of frequencies
    #   create set of known numbers
    #   
    #   for all numbers:
    #       if number is in known numbers:
    #           add freq[number] += 1
    #
    #       if number is not in known numbers:
    #           set freq[number] = 1
    #
    #   make pairs (number, frequency)
    #   sort pairs by frequency
    #   make list of numbers ordered by frequency
    #
    #   make empty output list
    #   for i in range(k):
    #       add ith number from the number order list to the output list
    #   
    #   return output

        freq = {}
        known = set()

        for number in nums:
            if number in known:
                freq[number] += 1

            else:
                freq[number] = 1
                known.add(number)

        pairs = set()
        for number in nums:
            pair = (number, freq[number])
            pairs.add(pair)

        sorts = sorted(pairs, key=lambda p: p[1], reverse=True) #?
        output = []

        for i in range(k):
            output.append(sorts[i][0])
        return output
        



