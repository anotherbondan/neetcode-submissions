class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
            rows = defaultdict(set)
            cols = defaultdict(set)
            boxes = defaultdict(set)

            for r in range(9):
                for c in range(9):
                    item = board[r][c]
                    if item == ".":
                        continue
                    if (item in rows[r] or item in cols[c] or item in boxes[(r//3, c//3)]): return False
                    else:
                        rows[r].add(item)
                        cols[c].add(item)
                        boxes[(r//3, c//3)].add(item)

            return True
                    
                        