class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        el_to_remove = "."

        # rows
        for row in board:
            clear_row = [cell for cell in row if cell != el_to_remove]
            print(clear_row)
            if len(clear_row) != len(set(clear_row)):
                return False

        # cols
        columns = defaultdict(list)
        for row in board:
            for j, col_cell in enumerate(row):
                columns[j].append(col_cell)

        for col in columns.values():
            clear_column = [cell for cell in col if cell != el_to_remove]
            print(clear_column)
            if len(clear_column) != len(set(clear_column)):
                return False

        # sub-boxes
        boxes = defaultdict(list)
        for i, row in enumerate(board):
            for j, cell in enumerate(row):
                boxes[j // 3, i // 3].append(cell)

        for box in boxes.values():
            clear_box = [cell for cell in box if cell != el_to_remove]
            print(clear_box)
            if len(clear_box) != len(set(clear_box)):
                return False
        
        return True