import tkinter as tk
import heapq

# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("AI Traffic Path Finder (A*)")
root.geometry("600x650")

# ---------------- GRID SETTINGS ----------------
ROWS = 20
CELL_SIZE = 30

grid = [[0 for _ in range(ROWS)] for _ in range(ROWS)]

# Cell types
EMPTY = 0
TRAFFIC = 1
START = 2
END = 3
PATH = 4

start = None
end = None

# ---------------- CANVAS ----------------
canvas = tk.Canvas(root, width=600, height=600, bg="white")
canvas.pack()

# ---------------- DRAW GRID ----------------
def draw_grid():
    canvas.delete("all")

    for i in range(ROWS):
        for j in range(ROWS):
            x1 = j * CELL_SIZE
            y1 = i * CELL_SIZE
            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE

            color = "white"

            if grid[i][j] == TRAFFIC:
                color = "orange"
            elif grid[i][j] == START:
                color = "green"
            elif grid[i][j] == END:
                color = "red"
            elif grid[i][j] == PATH:
                color = "yellow"

            canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="gray")

# ---------------- HEURISTIC ----------------
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# ---------------- A* ALGORITHM ----------------
def astar(start, end):
    open_list = []
    heapq.heappush(open_list, (0, start))

    g_cost = {start: 0}
    parent = {}

    while open_list:
        current = heapq.heappop(open_list)[1]

        if current == end:
            break

        x, y = current

        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
            nx, ny = x + dx, y + dy

            if 0 <= nx < ROWS and 0 <= ny < ROWS:

                # Traffic cost
                cost = 1
                if grid[nx][ny] == TRAFFIC:
                    cost = 5

                new_g = g_cost[current] + cost

                if (nx, ny) not in g_cost or new_g < g_cost[(nx, ny)]:
                    g_cost[(nx, ny)] = new_g
                    f = new_g + heuristic((nx, ny), end)

                    heapq.heappush(open_list, (f, (nx, ny)))
                    parent[(nx, ny)] = current

    return parent

# ---------------- DRAW PATH ----------------
def draw_path(parent, start, end):
    node = end

    while node != start and node in parent:
        node = parent[node]
        x, y = node
        grid[x][y] = PATH

    draw_grid()

# ---------------- MOUSE CLICK ----------------
def click(event):
    global start, end

    row = event.y // CELL_SIZE
    col = event.x // CELL_SIZE

    if row >= ROWS or col >= ROWS:
        return

    # Left click → add traffic
    if event.num == 1:
        grid[row][col] = TRAFFIC

    draw_grid()

canvas.bind("<Button-1>", click)

# ---------------- KEYBOARD CONTROL ----------------
def key(event):
    global start, end

    x = canvas.winfo_pointerx() - canvas.winfo_rootx()
    y = canvas.winfo_pointery() - canvas.winfo_rooty()

    row = y // CELL_SIZE
    col = x // CELL_SIZE

    if row >= ROWS or col >= ROWS:
        return

    # Set start
    if event.char == "s":
        if start:
            grid[start[0]][start[1]] = EMPTY
        start = (row, col)
        grid[row][col] = START

    # Set end
    elif event.char == "d":
        if end:
            grid[end[0]][end[1]] = EMPTY
        end = (row, col)
        grid[row][col] = END

    draw_grid()

root.bind("<Key>", key)

# ---------------- RUN A* ----------------
def run(event=None):
    if start and end:
        parent = astar(start, end)
        draw_path(parent, start, end)

root.bind("<space>", run)

# ---------------- RESET ----------------
def reset(event=None):
    global grid, start, end
    grid = [[0 for _ in range(ROWS)] for _ in range(ROWS)]
    start = None
    end = None
    draw_grid()

root.bind("r", reset)

# ---------------- INIT ----------------
draw_grid()
root.mainloop()
