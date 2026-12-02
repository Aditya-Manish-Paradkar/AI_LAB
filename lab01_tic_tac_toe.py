# Lab-1 : Tic-Tac-Toe  (Player = "X", AI = "O" using random.choice)
import random

a = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]   # 2D array, 0 = empty cell
i = 0                                    # moves played so far
w = 8
list1 = [0, 1, 2]


def show():
    print(a[0][0], a[0][1], a[0][2])
    print(a[1][0], a[1][1], a[1][2])
    print(a[2][0], a[2][1], a[2][2])
    print()


def has_won(mark):
    # any row
    if any(row[0] == row[1] == row[2] == mark for row in a):
        return True
    # any column
    if any(a[0][j] == a[1][j] == a[2][j] == mark for j in list1):
        return True
    # both diagonals
    if a[0][0] == a[1][1] == a[2][2] == mark or a[2][0] == a[1][1] == a[0][2] == mark:
        return True
    return False


result = "Draw"
while i < 9:
    # ---------- player's turn ----------
    show()
    while True:
        h = int(input("Enter h: "))
        v = int(input("Enter v: "))
        if 0 <= h < 3 and 0 <= v < 3 and a[h][v] == 0:
            a[h][v] = "X"
            break
        print("Cell not valid / not empty, enter again")
    i += 1
    if has_won("X"):
        result = "player wins"
        break
    if i == 9:                      # board full -> draw
        break

    # ---------- AI's turn (random empty cell) ----------
    while True:
        a_h = random.choice(list1)
        a_v = random.choice(list1)
        if a[a_h][a_v] == 0:
            a[a_h][a_v] = "O"
            break
    i += 1
    if has_won("O"):
        result = "AI wins"
        break

show()
print(result)
