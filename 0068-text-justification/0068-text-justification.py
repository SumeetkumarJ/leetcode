class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        result = []
        line = []
        length = 0

        for word in words:
            if length + len(line) + len(word) > maxWidth:
                spaces = maxWidth - length
                gaps = len(line) - 1

                if gaps == 0:
                    result.append(line[0].ljust(maxWidth))
                else:
                    space, extra = divmod(spaces, gaps)

                    for i in range(gaps):
                        line[i] += " " * (space + (i < extra))

                    result.append("".join(line))

                line = []
                length = 0

            line.append(word)
            length += len(word)

        result.append(" ".join(line).ljust(maxWidth))

        return result