class Solution:
    # Accepted but slow
    def exist(self, board: list[list[str]], word: str) -> bool:
        if not board:
            return False

        self.row, self.col = len(board), len(board[0])
        self.found = False

        def search(i, j, remaining):
            if self.found:
                return

            if remaining == "":
                self.found = True
                return

            if (i < 0) or (self.row <= i) or (j < 0) or (self.col <= j):
                return

            char = board[i][j]

            board[i][j] = "_"
            if remaining[0] == char:
                search(i + 1, j, remaining[1:])
                search(i - 1, j, remaining[1:])
                search(i, j + 1, remaining[1:])
                search(i, j - 1, remaining[1:])
            board[i][j] = char
            return

        for i in range(self.row):
            for j in range(self.col):
                search(i, j, word)

        return self.found

    def exist_optimize(self, board: list[list[str]], word: str) -> bool:
        if not board:
            return False

        self.row, self.col = len(board), len(board[0])
        self.found = False
        self.word_len = len(word)

        def search(i, j, progress):
            if progress == self.word_len:
                self.found = True
                return

            if (i < 0) or (self.row <= i) or (j < 0) or (self.col <= j):
                return

            if word[progress] == board[i][j]:
                char = board[i][j]
                board[i][j] = "_"
                search(i + 1, j, progress + 1) or search(i - 1, j, progress + 1) or search(i, j + 1, progress + 1) or search(i, j - 1, progress + 1)
                board[i][j] = char

        for i in range(self.row):
            for j in range(self.col):
                self.found or search(i, j, 0)

        return self.found


# print(
#     Solution().exist(
#         [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCB"
#     )
# )
print(
    Solution().exist(
        [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "SEE"
    )
)
# print(
#     Solution().exist(
#         [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ADC"
#     )
# )
