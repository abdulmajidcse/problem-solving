class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s
        
        zigzag = []
        for _ in range(numRows):
            zigzag.append([])

        i = 0
        is_increment = True
        for ch in s:
            zigzag[i].append(ch)
            if i + 1 == numRows:
                is_increment = False
            elif i == 0:
                is_increment = True

            if is_increment:
                i += 1
            else:
                i -= 1

        result = ""
        for zig in zigzag:
            result += "".join(zig)

        return result
    