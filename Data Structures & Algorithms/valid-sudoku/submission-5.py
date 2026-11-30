class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_dict = defaultdict(list)
        col_dict = defaultdict(list)
        box_dict = defaultdict(list)

        sub_box_points = [1,4,7]
        current_box_point = tuple([1,1])

        # what are we checking?
        # if there are duplicates in a row, in a column, or in a subbox
        # for subbox, we need to store by 1-9, 

        for i in range(len(board)):
            for j in range(len(board[i])):
                val = board[i][j]
                if val != '.':
                    row_dict[i].append(val)
                    col_dict[j].append(val)
                    box_dict[(i // 3, j // 3)].append(val)

        for val in row_dict.values():
            val_set = set(val)
            if len(val_set) != len(val):
                return False
        for val in col_dict.values():
            val_set = set(val)
            if len(val_set) != len(val):
                return False
        for val in box_dict.values():
            val_set = set(val)
            if len(val_set) != len(val):
                return False
        return True

                    


