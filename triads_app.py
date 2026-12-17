import math
import os
import struct
import subprocess
import tempfile
import tkinter as tk
import wave

NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
COLORS = ["#e74c3c", "#e67e22", "#f1c40f", "#2ecc71", "#1abc9c", "#3498db",
          "#2c3e50", "#9b59b6", "#e84393", "#16a085", "#d35400", "#7f8c8d"]
INVERSIONS = ["Root position", "1st inversion", "2nd inversion"]

WHITE = [0, 2, 4, 5, 7, 9, 11]                 # white keys in one octave
BLACK = {1: 0, 3: 1, 6: 3, 8: 4, 10: 5}        # black key -> white key it sits after
KW, KH = 30, 110                                # key width and height


def voicing(i, inv):
    """Keys (0-23) for the major triad on root i in inversion inv (0, 1 or 2).
    I = root-3rd-5th, II = 3rd-5th-root, III = 5th-root-3rd."""
    keys_ = [i, i + 4, i + 7, i + 12, i + 16][inv:inv + 3]
    if keys_[2] > 23:                           # keep it on the 2-octave keyboard
        keys_ = [k - 12 for k in keys_]
    return keys_


def make_wav(keys_):
    """Write the chord to a small .wav file and return its path."""
    rate, length = 22050, 1.5
    freqs = [261.63 * 2 ** (k / 12) for k in keys_]   # key 0 = middle C
    frames = bytearray()
    for n in range(int(rate * length)):
        t = n / rate
        fade = math.exp(-3 * t)                         # piano-like fade out
        s = sum(math.sin(2 * math.pi * f * t) for f in freqs) / len(freqs)
        frames += struct.pack("<h", int(s * fade * 0.6 * 32767))
    path = os.path.join(tempfile.gettempdir(), f"triad_{'_'.join(map(str, keys_))}.wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(bytes(frames))
    return path


def play(keys_):
    if not sound_on.get():
        return
    try:
        subprocess.Popen(["afplay", make_wav(keys_)])   # afplay is built into macOS
    except Exception:
        pass                                             # no sound, but the app keeps working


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


def show_triad(root=None):
    global current
    if root is not None:
        current = root
    if current is None:
        return
    i = NOTES.index(current)
    inv = inversion.get()
    keys_ = voicing(i, inv)
    chord = [NOTES[k % 12] for k in keys_]
    color = COLORS[i]
    result.config(text=f"{current} major:  {' - '.join(chord)}", bg=color, fg="white")
    inv_label.config(text=INVERSIONS[inv])
    draw_keyboard(lit=set(keys_), color=color)
    play(keys_)


current = None

window = tk.Tk()
window.title("Major Triad Finder")
window.geometry("620x470")
window.lift()
window.attributes("-topmost", True)

inversion = tk.IntVar(value=0)
sound_on = tk.BooleanVar(value=True)

tk.Label(window, text="Pick a root note", font=("Helvetica", 18)).pack(pady=12)

row = tk.Frame(window)
row.pack()
for n in NOTES:
    tk.Button(row, text=n, width=3, command=lambda n=n: show_triad(n)).pack(side="left", padx=2)

inv_row = tk.Frame(window)
inv_row.pack(pady=10)
tk.Label(inv_row, text="Inversion:").pack(side="left", padx=4)
for v, name in enumerate(["I", "II", "III"]):
    tk.Radiobutton(inv_row, text=name, variable=inversion, value=v, width=4,
                   indicatoron=False, command=show_triad).pack(side="left", padx=2)
tk.Checkbutton(inv_row, text="Sound", variable=sound_on).pack(side="left", padx=12)

keys = tk.Canvas(window, width=14 * KW + 1, height=KH + 1, highlightthickness=0)
keys.pack(pady=10)
draw_keyboard()

result = tk.Label(window, text="", font=("Helvetica", 28, "bold"), padx=20, pady=10)
result.pack(pady=(10, 0))
inv_label = tk.Label(window, text="", font=("Helvetica", 14))
inv_label.pack()

window.mainloop()
