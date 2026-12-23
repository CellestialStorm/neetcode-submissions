class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen = {
            0: [],
            1: [],
            2: [],
            3: [],
            4: [],
            5: [],
            6: [],
            7: [],
            8: []
        }
        col = {
            0: [],
            1: [],
            2: [],
            3: [],
            4: [],
            5: [],
            6: [],
            7: [],
            8: []
        }
        boxes = {
            0: [],
            1: [],
            2: [],
            3: [],
            4: [],
            5: [],
            6: [],
            7: [],
            8: []
        }
        for i in range(len(board)):
            for j in range(len(board[i])):
                box_id = (i // 3) * 3 + (j // 3)
                if board[i][j] == ".":
                    continue
                if board[i][j] in seen[i]:
                    return False
                if board[i][j] in col[j]:
                    return False
                if board[i][j] in boxes[box_id]:
                    return False
                boxes[box_id].append(board[i][j])
                seen[i].append(board[i][j])
                col[j].append(board[i][j])
        return True