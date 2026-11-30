class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_dict = defaultdict(set)
        col_dict = defaultdict(set)
        square_dict = defaultdict(set)

        for r in range(9):
            for c in range(9):
                current_num = board[r][c]
                if current_num == ".":
                    continue
                if (current_num in row_dict[r] or
                    current_num in col_dict[c] or
                    current_num in square_dict[(r//3,c//3)]):
                    return False
                row_dict[r].add(current_num)
                col_dict[c].add(current_num)
                square_dict[(r//3, c//3)].add(current_num)
        return True