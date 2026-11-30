class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # To find all non-surrounded regions, run DFS from edge 'O's
        # Add to set
        # Iterate through cells and if an 'O' isn't in edge set, make it an 'X'
        ROWS, COLS = len(board), len(board[0])

        safe = set()

        moves = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        def dfs(r, c):
            # invariant: cell that's called on has been fully explored and is a 'O'
            nonlocal safe

            safe.add((r, c))

            for dr, dc in moves:
                nr, nc = r + dr, c + dc
                if not 0 <= nr < ROWS or not 0 <= nc < COLS:
                    continue

                if board[nr][nc] == 'O' and (nr, nc) not in safe:
                    dfs(nr, nc)



        for r in range(ROWS):
            if board[r][0] == 'O':
                dfs(r, 0)
            if board[r][COLS - 1] == 'O':
                dfs(r, COLS - 1)

        for c in range(COLS):
            if board[0][c] == 'O':
                dfs(0, c)
            if board[ROWS - 1][c] == 'O':
                dfs(ROWS - 1, c)


        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == 'O' and (r, c) not in safe:
                    board[r][c] = 'X'

    # Time  O(m * n)
    # Space O(m * n)
