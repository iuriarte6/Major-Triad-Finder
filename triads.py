NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
FLATS = {"Db": "C#", "Eb": "D#", "Gb": "F#", "Ab": "G#", "Bb": "A#"}

def major_triad(root):
    root = FLATS.get(root, root)          # turn Bb into A#, etc.
    start = NOTES.index(root)             # where the root sits in the list
    third = NOTES[(start + 4) % 12]       # 4 half-steps up
    fifth = NOTES[(start + 7) % 12]       # 7 half-steps up
    return [root, third, fifth]

while True:
    note = input("Root note (or q to quit): ").strip().capitalize()
    if note == "Q":
        break
    if note not in NOTES and note not in FLATS:
        print("Try a note like C, F#, or Bb.")
        continue
    print(f"{note} major: {' - '.join(major_triad(note))}")