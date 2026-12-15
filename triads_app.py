import tkinter as tk

NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
COLORS = ["#e74c3c", "#e67e22", "#f1c40f", "#2ecc71", "#1abc9c", "#3498db",
          "#2c3e50", "#9b59b6", "#e84393", "#16a085", "#d35400", "#7f8c8d"]

WHITE = [0, 2, 4, 5, 7, 9, 11]                 # white keys in one octave
BLACK = {1: 0, 3: 1, 6: 3, 8: 4, 10: 5}        # black key -> white key it sits after
KW, KH = 30, 110                                # key width and height

def draw_keyboard(lit=(), color="white"):
    keys.delete("all")
    for octave in range(2):
        for j, pc in enumerate(WHITE):
            s = octave * 12 + pc
            x = (octave * 7 + j) * KW
            keys.create_rectangle(x, 0, x + KW, KH, outline="black",
                                  fill=color if s in lit else "white")
        for pc, j in BLACK.items():
            s = octave * 12 + pc
            x = (octave * 7 + j + 1) * KW - 9
            keys.create_rectangle(x, 0, x + 18, KH * 0.6, outline="black",
                                  fill=color if s in lit else "black")

def show_triad(root):
    i = NOTES.index(root)
    chord = [root, NOTES[(i + 4) % 12], NOTES[(i + 7) % 12]]
    color = COLORS[i]
    result.config(text=f"{root} major:  {' - '.join(chord)}", bg=color, fg="white")
    draw_keyboard(lit={i, i + 4, i + 7}, color=color)

window = tk.Tk()
window.title("Major Triad Finder")
window.geometry("560x400")
window.lift()
window.attributes("-topmost", True)

tk.Label(window, text="Pick a root note", font=("Helvetica", 18)).pack(pady=12)

row = tk.Frame(window)
row.pack()
for n in NOTES:
    tk.Button(row, text=n, width=3, command=lambda n=n: show_triad(n)).pack(side="left", padx=2)

keys = tk.Canvas(window, width=14 * KW + 1, height=KH + 1, highlightthickness=0)
keys.pack(pady=15)
draw_keyboard()

result = tk.Label(window, text="", font=("Helvetica", 28, "bold"), padx=20, pady=10)
result.pack(pady=10)

window.mainloop()