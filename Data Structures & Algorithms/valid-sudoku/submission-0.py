class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [[False] * 9 for _ in range(9)]
        cols = [[False] * 9 for _ in range(9)]
        boxes = [[False] * 9 for _ in range(9)]

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue

                num = int(board[r][c]) - 1  # Convert '1'-'9' into index 0-8
                box_id = (r // 3) * 3 + (c // 3)

                # If already True in any table, we found a duplicate!
                if rows[r][num] or cols[c][num] or boxes[box_id][num]:
                    return False

                # Mark as seen (True) in all three tables
                rows[r][num] = True
                cols[c][num] = True
                boxes[box_id][num] = True

        return True