import tkinter as tk
from tkinter import colorchooser, simpledialog, filedialog, messagebox
import json

GRID_SIZE = 32
CELL_SIZE = 20
CENTER_HIGHLIGHT_COLOR = "#222222"
BOLD_LINE_EVERY = 8

class FrameEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Pixel Frame Editor with Toggle + Guides")
        self.frames = []
        self.current_frame = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]
        self.duration = 0.5
        self.color = "#FF4080"

        canvas_width = GRID_SIZE * CELL_SIZE
        canvas_height = GRID_SIZE * CELL_SIZE
        self.canvas = tk.Canvas(root, width=canvas_width, height=canvas_height, bg="black")
        self.canvas.pack()

        self.canvas.bind("<Button-1>", self.draw)

        # Buttons
        btns = tk.Frame(root)
        btns.pack(pady=10)

        tk.Button(btns, text="Choose Color", command=self.choose_color).grid(row=0, column=0, padx=5)
        tk.Button(btns, text="Set Duration", command=self.set_duration).grid(row=0, column=1, padx=5)
        tk.Button(btns, text="Add Frame", command=self.add_frame).grid(row=0, column=2, padx=5)
        tk.Button(btns, text="Clear Frame", command=self.clear_frame).grid(row=0, column=3, padx=5)
        tk.Button(btns, text="Export JSON", command=self.export_json).grid(row=0, column=4, padx=5)

        self.rects = [[None] * GRID_SIZE for _ in range(GRID_SIZE)]
        self.draw_grid()

    def draw_grid(self):
        self.canvas.delete("all")
        for y in range(GRID_SIZE):
            for x in range(GRID_SIZE):
                fill_color = CENTER_HIGHLIGHT_COLOR if 14 <= x < 18 and 14 <= y < 18 else "black"
                rect = self.canvas.create_rectangle(
                    x * CELL_SIZE, y * CELL_SIZE,
                    (x + 1) * CELL_SIZE, (y + 1) * CELL_SIZE,
                    fill=fill_color, outline="gray"
                )
                self.rects[y][x] = rect

        # Bold guide lines every 8 blocks
        for i in range(0, GRID_SIZE + 1):
            weight = 2 if i % BOLD_LINE_EVERY == 0 else 1
            self.canvas.create_line(i * CELL_SIZE, 0, i * CELL_SIZE, GRID_SIZE * CELL_SIZE,
                                    fill="gray60", width=weight)
            self.canvas.create_line(0, i * CELL_SIZE, GRID_SIZE * CELL_SIZE, i * CELL_SIZE,
                                    fill="gray60", width=weight)

    def draw(self, event):
        x = event.x // CELL_SIZE
        y = event.y // CELL_SIZE
        if 0 <= x < GRID_SIZE and 0 <= y < GRID_SIZE:
            # Toggle the cell state
            self.current_frame[y][x] = 1 - self.current_frame[y][x]
            fill_color = self.color if self.current_frame[y][x] else (
                CENTER_HIGHLIGHT_COLOR if 14 <= x < 18 and 14 <= y < 18 else "black"
            )
            self.canvas.itemconfig(self.rects[y][x], fill=fill_color)

    def choose_color(self):
        color = colorchooser.askcolor(title="Pick cell color")[1]
        if color:
            self.color = color

    def set_duration(self):
        dur = simpledialog.askfloat("Duration", "Enter frame duration in seconds:", initialvalue=self.duration)
        if dur is not None:
            self.duration = dur

    def add_frame(self):
        frame_data = {
            "duration": self.duration,
            "grid": ["".join(["1" if c else "0" for c in row]) for row in self.current_frame]
        }
        self.frames.append(frame_data)
        self.clear_frame()
        messagebox.showinfo("Frame Added", f"Frame added with duration {self.duration}s.")

    def clear_frame(self):
        self.current_frame = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]
        self.draw_grid()

    def export_json(self):
        export = {
            "title": "Test",
            "text": "Test",
            "font": "consolas",
            "font_size": 26,
            "grid": {
                "width": GRID_SIZE,
                "height": GRID_SIZE,
                "cell_size": CELL_SIZE
            },
            "colors": {
                "bg": [10, 10, 20],
                "alive": [255, 64, 128],
                "text": [255, 255, 255]
            },
            "animation": {
                "type": "frame_sequence",
                "auto_close": False,
                "frames": self.frames
            }
        }

        file_path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON", "*.json")])
        if file_path:
            with open(file_path, "w") as f:
                json.dump(export, f, indent=2)
            messagebox.showinfo("Exported", f"Frames exported to:\n{file_path}")

if __name__ == "__main__":
    root = tk.Tk()
    app = FrameEditor(root)
    root.mainloop()
