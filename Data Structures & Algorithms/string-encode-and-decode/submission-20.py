class Solution:

    # Encode:
    #   Idea: list -> modified list -> string
    #   
    #   Example:
    #   ["hello\new", "bob"] -> ["hello\slashnew","bob"] (map "\" -> "\slash")
    #   ["hello\slashnew","bob"] -> "hello\slashnew\newbob" (add \new and conglomerate)
    #   return string
    
    # Decode:
    #   Idea: string -> modified list -> list
    #
    #   Example:
    #   "hello\slashnew\newbob" -> ["hello\slashnew","bob"] (seperate and remove \new)
    #   ["hello\slashnew","bob"] -> ["hello\new","bob"] (map "\slash" -> "\")
    #   return list

    ###################################################################################
    
    #   (map "\" -> "\slash"):
    #   for all words in input
        #   for all letters:
        #       if letter == "\"
        #           replace with "\slash"


    #   (add \new and conglomerate):
    #   string = ""
    #   for word in list:
    #       string += "\new"
    #       string += word


    #   (seperate and remove \new):
    #   read = ""
    #   mapped = []
    #   word = ""
    #
    #   for all letters in string:
    #       word += letter
    #
    #       (check) if letter is "\":           (detect \)
    #           then start reading letters
    #           so, read = "\"
    #       
    #       if read is not "":                  (check if there is a \)
    #       
    #           if len(read) = len("\new"):     (detect if part of the string is \new)
    #               (check) if read is \new:
    #                   if read is "\new" then split string in two
    #                   
    #                   first half = "{word}\new", 
    #                   first half = "{word}" (remove last 4 characters)
    #                   reset word = ""
    #                   reset read = ""
    #
    #                   add first half to mapped
    #
    #               else (if read is not \new):  (if word after \ is not \new, then ignore and reset read)
    #                   reset read to ""
    

    #   (map "\slash" -> "\")
    #   output = ""
    #   for all items in mapped:
    #       letter_count = 0
    #       word_count = 0
    #
    #       for all letters in an item:
    #           
    #           (check) if letter is "\":      (detect \), \ must necessarily be followed by slash so
    #               if it is then remove "slash" after "\"
    #               \ occurs at count = n, so:
    #               first = first n letters of item
    #               second = letters after n+5 in item
    #               word = first + second
    #               output += word
    #               
    #
    #           add 1 to count after letter stuff is done
    #       add 1 to word count after word is mapped

    #############################################################################################

    def encode(self, strs: List[str]) -> str:
        string = ""
        
        for item in strs:
            word = ""

            # (map "\" -> "\slash"):
            for letter in item:

                if letter == "\\":
                    word += "\\slash"
                else:
                    word += letter

            # (conglomerate and add \new):
            string += word
            string += "\\new"
            
        return string

    def decode(self, s: str) -> List[str]:
        read = ""
        mapped = []
        word = ""

        # (seperate and remove \new):

        for letter in s:
            word += letter
        
            if letter == "\\":      # (detect \)
                read = letter
              
            elif read != "":          # (check if there is a \something)
                read += letter

            if len(read) == len("\\new"):     # (detect if part of the string is \new)
                if read == "\\new":
                    first = word[:-4]
                    word = "" # reset word
                    mapped.append(first)
                
                read = ""
                
                
        # (map "\slash" -> "\")
        output = []
        output = []

        for item in mapped:
            count = 0
            word = ""

            while count < len(item):
                if item[count:count+6] == "\\slash":
                    word += "\\"
                    count += 6
                else:
                    word += item[count]
                    count += 1

            output.append(word)

        return output