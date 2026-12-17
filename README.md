# Major Triad Finder

My first coding project: a tool that finds the **major triad** (the three notes of a major chord) for any root note.

A major triad is the root, the note 4 half-steps up (the 3rd), and the note 7 half-steps up (the 5th).
For example, C major is C - E - G.

## What's in here

| File | What it is |
| --- | --- |
| `hello.py` | My very first Python program. Asks your name and says hi. |
| `triads.py` | Triad finder that runs in the terminal. Type a root note (like `C`, `F#` or `Bb`) and it prints the chord. |
| `triads_app.py` | Desktop app (tkinter) with 12 colored root buttons, I / II / III inversions, chord sound, and a two-octave keyboard that lights up the chord. |
| `Triad Finder.spec` | Settings PyInstaller used to turn `triads_app.py` into a Mac app. |
| `web/index.html` | Web version that works on phones: colored chord box, keyboard, I / II / III inversion buttons, and it plays the chord. |

## How to run it

Terminal version:

```
python triads.py
```

Desktop app (needs a Python that includes tkinter, such as Anaconda):

```
python triads_app.py
```

Web version: double-click `web/index.html` to open it in your browser.
