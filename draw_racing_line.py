import matplotlib.pyplot as plt
import numpy as np

def read_track():
    npy_file_path = 'reinvent_base.npy'
    data = np.load(npy_file_path)

    center_line = [row[0:2] for row in data]   # [x, y]
    left_boundary = [row[2:4] for row in data] # [x, y]
    right_boundary = [row[4:6] for row in data]# [x, y]

    return {
        'center_line': center_line,
        'left_boundary_line': left_boundary,
        'right_boundary_line': right_boundary
    }

def draw_track(ax, center_line, left_boundary_line, right_boundary_line):
    # center
    lx = [p[0] for p in center_line]
    ly = [p[1] for p in center_line]
    ax.plot(lx, ly, "-o", color="green", label="center", markersize=2)

    # left
    lx = [p[0] for p in left_boundary_line]
    ly = [p[1] for p in left_boundary_line]
    ax.plot(lx, ly, "-", color="red", label="left")

    # right
    lx = [p[0] for p in right_boundary_line]
    ly = [p[1] for p in right_boundary_line]
    ax.plot(lx, ly, "-", color="red", label="right")

    # small cross-line at start (left -> center -> right)
    lx = [left_boundary_line[0][0], center_line[0][0], right_boundary_line[0][0]]
    ly = [left_boundary_line[0][1], center_line[0][1], right_boundary_line[0][1]]
    ax.plot(lx, ly, "-", color="black", linewidth=1)

def draw_points(ax, points):
    if not points:
        return
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    ax.plot(xs, ys, "o-", color="blue", markersize=4, linewidth=1.5)

track = read_track()
drawn_points = [tuple(track['center_line'][0])]  # ensure tuple for consistency

fig, ax = plt.subplots()
ax.set_aspect("equal", adjustable="datalim")

def update_plot():
    ax.cla() 
    draw_track(ax, track['center_line'], track['left_boundary_line'], track['right_boundary_line'])
    draw_points(ax, drawn_points)
    ax.set_title("Click to add racing line points | Backspace: undo")
    ax.legend(loc="best")
    fig.canvas.draw_idle()

def undo():
    if drawn_points and len(drawn_points) > 1:
        drawn_points.pop()
        update_plot()

def onclick(event):
    drawn_points.append((event.xdata, event.ydata))
    update_plot()

def save_points(points):
    if not points:
        print("No points to save.")
        return
    arr = np.array(points)    
    np.save("racing_line.npy", arr)


def on_key(event):
    key = (event.key or "").lower()
    if key in ("backspace", "u"):
        undo()
    elif key == "e":
        save_points(drawn_points)

update_plot()

fig.canvas.mpl_connect('button_press_event', onclick)
fig.canvas.mpl_connect('key_press_event', on_key)
plt.show()
