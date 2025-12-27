def render(board: list[list[str]], winner: set[tuple[int, int]] | None) -> None:
    """Renders the game board to the console.

    ----------------------------------------------------------------------------

    ## The Board

    The `board` must be a list with as many rows as the final, square rendered
    output should be. It must also be in column-major order, meaning that each
    row in the list represents a column in the rendered output. For example, a
    list that looks like this:

    ```python
    board = [
        ["X", "X"],
        ["X", "O", "X"],
        ["O"],
        [],
        ["O"],
    ]
    ```

    Would map to an output that looks like this:
    ```text
        +---+---+---+---+---+
        |   |   |   |   |   |
        +---+---+---+---+---+
        |   |   |   |   |   |
        +---+---+---+---+---+
        |   | X |   |   |   |
        +---+---+---+---+---+
        | X | O |   |   |   |
        +---+---+---+---+---+
        | X | X | O |   | O |
        +---+---+---+---+---+
    ```

    The board can be a jagged list, with missing entries assumed to be blank.

    Each token in the board should be a single character wide; e.g. length = 1.

    ----------------------------------------------------------------------------

    ## Winning Cells

    When a winner has been found, you can pass in a set of (row, column) pairs
    indicating which of cells should be rendered with emphasis to highlight the
    winner. The `row` and `column` pairs should refer to the row and column of
    the list, **not** the final rendered product.

    As an example, if player one won with this board:

    ```text
        +---+---+---+---+---+
        |   |   |   |   |   |
        +---+---+---+---+---+
        |   |   |   | X |   |
        +---+---+---+---+---+
        |   |   | X | O |   |
        +---+---+---+---+---+
        |   | X | X | O |   |
        +---+---+---+---+---+
        | X | O | O | O | X |
        +---+---+---+---+---+
    ```

    We could highlight the winning cells using a set with the following values:

    ```python
    winner = { (0, 0), (1, 1), (2, 2), (3, 3) }
    ```

    This would produce a board that looks as follows:
        ```text
        +---+---+---+---+---+
        |   |   |   |   |   |
        +---+---+---+---+---+
        |   |   |   |(X)|   |
        +---+---+---+---+---+
        |   |   |(X)| O |   |
        +---+---+---+---+---+
        |   |(X)| X | O |   |
        +---+---+---+---+---+
        |(X)| O | O | O | X |
        +---+---+---+---+---+
    ```

    ----------------------------------------------------------------------------

    Args:
        board (list[list[str]]): A column-major list of the tokens to render.
        winner (set[tuple[int, int]] | None): A set of row/column pairs marking\
            the winning cells of the board. Each tuple should be a (row, col)\
            pair, where the `row` and `col` are the respective values **in the\
            list, not render**. If there is no winner, this should be `None`.

    Exceptions:
        Asserts if the size of the board is not at least 4.
    """
    size = len(board)  # Make sure length makes sense...
    assert size >= 4, f"The board size must be >= 4, not {size}"

    # Make winner an empty set it if was None
    if not isinstance(winner, set):
        winner = set[tuple[int, int]]()

    for R in range(0, size):  # Rows (for printing)
        print("    ", "+---" * size, "+", sep="")

        print("    ", end="")
        for C in range(size):  # Columns (for printing)
            if R < len(board[C]):  # Check if there's really data
                # Note that `C` is first; column-major order!
                token = board[R][C]

                # Note that `(R, C)` is about the list itself, not the render!
                if winner.issuperset(((R, C),)):
                    print(f"|({token:1})", end="")  # Winner!
                else:
                    print(f"|{token:^3}", end="")

            else:  # Jagged; assume blank
                print("|   ", end="")
        print("|")
    print("    ", "+---" * size, "+", sep="")


def mark_winner(player: int, cells: set[tuple[int, int]] | None) -> None:
    """A special function for the Ag to know who won a match. If no one won as
    there was a tie, you should indicate player `0` won and provide an empty
    set.

    For your code, this doesn't do anything, but it will have special meaning to
    the Ag. You do not need to write any code for this function.

    Args:
        player (int): The player who won; either `1` or `2`. If no one won,\
            this should be `0`.
        cells (set[tuple[int, int]] | None): The cells that caused the win, as\
            a set of (row, col) pairs into the list, not the rendered board. If
            no one won, this should be `None`.
    """
    pass
PLAYER_DATA: dict[int, tuple[str, str]] = {
   0: ("X", "Player 1: input row and column: X> "),
   1: ("O", "Player 2: input row and column: O> "),
}
"""A data dictionary containing a token and request prompt."""

def init(size) -> list[list[str]]:
   """Creates a new, empty board.

    Returns:
        list[list[str]]: An empty 7x7 board or size requested.
    """
   board = []
   for _ in range(size):
       row = []
       for _ in range(size):
           row.append("")
       board.append(row)
   return board

def get(player: int) -> tuple[int, int]:
  # """Gets and converts user input into a row/col pair.

   # Args:
    #    player (str): The player to prompt; `0` for player one and `1` for
     #   player two.

   # Returns:
        #tuple[int, int]: The row and column selected by the user.
   # """
    print("Please enter a col: ")
    while True:
        inputCol = input(PLAYER_DATA[player][1])
        if len(inputCol) != 1:
            print("Enter Only One Interger")
        else:
            try:
                col = int(inputCol)
                bad_col = False
            except ValueError:
                bad_col = True
            
            if bad_col == True:
                print("Column input is invalid")
            else:
                return col

def find_row(board, col):
    for i in range(len(board) - 1, -1, -1):
        if board[i][col] == "":
            return i

def put(player: int, col: int, board: list[list[str]]):
   #"""Puts a token on the board.

    #Args:
        #player (str): The player to place; `0` for player one and `1` for
        #player two.
        #row (int): The row to place the token on.
        #col (int): The column to place to token on.
        #board (list[list[str]]): The board.

    #Exceptions:
        #Assert when trying to place a token in an invalid cell.
    #"""
    assert (col < len(board) and col >= 0), "Column is out of bounds"
    row = find_row(board, col)
    assert row != None, "There is already a token in the cell"
    board[row][col] = PLAYER_DATA[player][0]
    return board, row

def won(player: int, row: int, col: int, board: list[list[str]]) -> tuple:
   #"""Check if the token has won after taking the row and column specified.

    #Args:
        #token (str): The token to check.
        #row (int): The row that was just taken.
        #col (int): The column that was just taken.
        #board (list[list[str]]): The board.

    #Returns:
        #bool: If the token won (has three in a row).
    #"""
    token = PLAYER_DATA[player][0]
    #across----------------------------------
    count = 0
    colCount = 0
    lst =[]
    for item in board[row]:
        if item == token:
            count += 1
            tup = tuple((row, colCount))
            lst += [tup]
            if count == 4:
                return True, lst
        else:
            count = 0
            lst = []
        colCount += 1
    #down--------------------------------------
    count = 0
    lst = []
    for i in range(len(board)):
        if board[i][col] == token:
            count += 1
            tup = tuple((i, col))
            lst += [tup]
            if count == 4:
                return True, lst
        else:
            count = 0
            lst = []
    
    #----------------------------- Left Top to Bottom Right
    count = 0
    lst = []
    for i in range(0, len(board) - 3):
        count = 0
        lst = []
        for a in range(0, len(board[i]) - i):
            if board[a][a + i] == token:
                count += 1
                tup = tuple((a, a + i))
                lst += [tup]
                if count == 4:
                    return True, lst
            else:
                count = 0
                lst = []
    count = 0
    lst = []
    for i in range(0, len(board) - 3):
        count = 0
        lst = []
        for a in range(0, len(board[i]) - i):
            if board[a + i][a] == token:
                count += 1
                tup = tuple((a + i, a))
                lst += [tup]
                if count == 4:
                    return True, lst
            else:
                count = 0
                lst = []
    #------------------------------ Left Bottom to Right Top
    count = 0
    decrease = 0
    lst = []
    for i in range(len(board) - 1, len(board) - 5, -1):
        count = 0
        lst = []
        for a in range(len(board) - decrease):
                if board[i - a][a] == token:
                    count += 1
                    tup = tuple((i - a, a))
                    lst += [tup]
                    if count == 4:
                        return True, lst
                else:
                    count = 0
                    lst = []
        decrease += 1
    count = 0
    decrease = 0
    start = 0
    lst = []
    if len(board) == 4:
        for j in range(len(board) - 1, len(board) - 5, -1): #change from 5 to 6
            i = len(board) - 1
            count = 0
            lst = []
            for a in range(decrease, len(board)):
                    if board[i - start][a] == token:
                        count += 1
                        tup = tuple((i - start, a))
                        lst += [tup]
                        if count == 4:
                            return True, lst
                    else:
                        count = 0
                        lst = []
                    start += 1
            start = 0
            decrease += 1
        lst = []
        return False, lst
    else:
        for j in range(len(board) - 1, len(board) - 6, -1): #change from 5 to 6
            i = len(board) - 1
            count = 0
            lst = []
            for a in range(decrease, len(board)):
                    if board[i - start][a] == token:
                        count += 1
                        tup = tuple((i - start, a))
                        lst += [tup]
                        if count == 4:
                            return True, lst
                    else:
                        count = 0
                        lst = []
                    start += 1
            start = 0
            decrease += 1
        lst = []
        return False, lst

def change(num, length):
    count = 0
    for i in range(length - 1, -1, -1):
            if num == i:
                num = count
                return num
            count += 1

def switch(lst, length):
    for i in range(len(lst)):
          tup = lst[i]
          newList = []
          newList += [tup[0]]
          newList += [tup[1]]
          original = newList[1]
          newList[1] = newList[0]
          newList[0] = original
          lst[i] = tuple(newList)
    for a in range(len(lst)):
        tup = lst[a]
        new = change(tup[1], length)
        newTup = tuple((tup[0], new))
        lst[a] = newTup
    lst = set(lst)
    return lst

def connect_four() -> None:
    size = input("What size board do you want?: ")
    while (not isinstance(size, int)):
        try:
            size = int(size)
            if size < 4:
                print("Board Needs to be at least 4")
                size = input("What size board do you want?: ")
        except ValueError:
            if size == "":
                size = 7
            else:
                size = input("What size board do you want?: ")
    if size == "":
        size = 7
    else:
        size = int(size)
    board = init(size)
    player = 0
    moves = 0
    winner = None
    render(board, winner)
    while True:
        if moves == size ** 2:
            print("There is a tie")
            mark_winner(0, None)
            return
        col = get(player)
        try:
            board, row = put(player, col, board)
            isWon = won(player, row, col, board)
            print(isWon[1])
            print(set(isWon[1]))
            if isWon[0] == True: 
                print(f"Player {player+1} won!")
                render(board, set(isWon[1]))
                #--------------------------------
                auto = switch(isWon[1], len(board))
                mark_winner(player + 1, auto)
                #-------------------------------------
                return False
            render(board, winner)
            print(board)
            player = (player + 1) % 2
            moves += 1
        except AssertionError:
            print("Try again!")
    pass  # TODO; Your code here



def main():
    connect_four()
    pass  # TODO; Your tests here


if __name__ == "__main__":
    main()
