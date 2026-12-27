class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        output = []
        sortees = set()
        index = {}

        #   for all words:
        #
        #       if sorted word is in the sorted words
        #           find sorted words index j
        #           add new word to j-th list in output
        #
        #       if sorted word not in sorted words
        #           add the new sorted word to the sorted words
        #           give sorted word index i in the index dictionary
        #           add new word to output

        for i in range(len(strs)):
            word = strs[i]
            sword = "".join(sorted(word))

            if sword in sortees:  
                j = index[sword] # sortees anagram index
                output[j].append(word)

            else:
                sortees.add(sword)
                index[sword] = len(output)
                output.append([f"{word}"])



    
        return output

