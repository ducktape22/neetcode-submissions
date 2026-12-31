class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ""

        for item in strs:
            word = ""

            # Map "\" -> "\slash"
            for letter in item:
                if letter == "\\":
                    word += "\\slash"
                else:
                    word += letter

            # Concatenate with \new inbetween
            string += word + "\\new"

        return string


    def decode(self, s: str) -> List[str]:
        output = []
        word = ""
        i = 0

        # Separate strings and undo escaping
        while i < len(s):

            if s[i:i+4] == "\\new":
                output.append(word)
                word = ""
                i += 4

            elif s[i:i+6] == "\\slash":
                word += "\\"
                i += 6

            else:
                word += s[i]
                i += 1

        return output