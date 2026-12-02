# Lab-2 : Vacuum cleaner agent (two 3x3 rooms, 1 = dirt, 0 = clean)

room1 = [[1, 0, 0],
         [0, 0, 0],
         [0, 0, 1]]

room2 = [[0, 0, 0],
         [0, 0, 1],
         [0, 0, 0]]


def show(room):
    for row in room:
        print(row)


def nearest_dirt(room, pos):
    """Closest dirty cell (Manhattan distance) from the agent's position."""
    dirt = [(r, c) for r in range(3) for c in range(3) if room[r][c] == 1]
    if not dirt:
        return None
    return min(dirt, key=lambda d: abs(d[0] - pos[0]) + abs(d[1] - pos[1]))


def clean_room(room):
    pos = (0, 0)
    path = [pos]                      # every move is stored -> counted as an action
    while True:
        target = nearest_dirt(room, pos)
        if target is None:            # no dirt left -> agent stops
            break
        r, c = pos
        while c != target[1]:         # move along the row first
            c += 1 if target[1] > c else -1
            path.append((r, c))
        while r != target[0]:         # then along the column
            r += 1 if target[0] > r else -1
            path.append((r, c))
        pos = (r, c)
        room[r][c] = 0                # suck the dirt
        print(f"Cleaned ({r},{c})")
        print("Path taken", path)
        show(room)
        print()
    return pos


print("Room1:")
show(room1)
print()
clean_room(room1)

print("Moving to Room 2")
print()
clean_room(room2)

print("Room cleaned")
print("The bot is in the last Room 2.")
