class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        result = []

        def backtrack(start, path):
            remaining = len(s) - start
            segments = 4 - len(path)

            if remaining < segments or remaining > segments * 3:
                return

            if len(path) == 4:
                if start == len(s):
                    result.append(".".join(path))
                return

            for i in range(start, min(start + 3, len(s))):
                part = s[start:i + 1]

                if len(part) > 1 and part[0] == "0":
                    break

                if int(part) > 255:
                    break

                path.append(part)
                backtrack(i + 1, path)
                path.pop()

        backtrack(0, [])
        return result