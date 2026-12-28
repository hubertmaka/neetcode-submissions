class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        el_to_remove = "."

        # rows
        for row in range(9):
            seen = set()
            for col in range(9):
                current = board[row][col]
                if current == ".":
                    continue
                elif current in seen:
                    return False
                else:
                    seen.add(current)
        
        # columns
        for col in range(9):
            seen = set()
            for row in range(9):
                current = board[row][col]
                if current == ".":
                    continue
                elif current in seen:
                    return False
                else:
                    seen.add(current)

        # sub-boxes
        for box in range(9):
            seen = set()
            for row in range(3):
                for col in range(3):
                    current = board[(box // 3) * 3 + row][(box % 3) * 3 + col]
                    if current == ".":
                        continue
                    elif current in seen:
                        return False
                    else:
                        seen.add(current)
        
        return True
