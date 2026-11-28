import math
import tkinter as tk
from tkinter import font


class IrisGUI:
    BACKGROUND = "#F5F2FA"
    SURFACE = "#FFFFFF"
    INK = "#231837"
    MUTED = "#60576E"
    ACCENT = "#5736A3"
    BORDER = "#E1D9ED"
    HINT = "The predicted species will appear here."

    def __init__(self, root, predict_species):
        self.predict_species = predict_species
        self.entries = []
        self.result = tk.StringVar(master=root)
        self.field_names = ("Sepal Length", "Sepal Width", "Petal Length", "Petal Width")

        families = font.families(root)
        self.family = next(
            (name for name in ("Segoe UI", "DejaVu Sans", "Helvetica") if name in families),
            font.nametofont("TkDefaultFont", root=root).actual("family"),
        )
        root.title("Iris Flower Classification")
        root.configure(bg=self.BACKGROUND)

        content = tk.Frame(root, bg=self.BACKGROUND, padx=26, pady=24)
        content.pack(fill="both", expand=True)

        header = tk.Frame(content, bg=self.INK, padx=23, pady=21)
        header.pack(fill="x")
        flower = tk.Canvas(header, width=68, height=72, bg=self.INK, highlightthickness=0)
        flower.pack(side="right", padx=(14, 0))
        self.draw_iris(flower)
        self.label(header, "Iris Flower Classification", self.INK, "#FFFFFF", 19, "bold").pack(anchor="w")
        self.label(
            header, "Enter four flower measurements in centimeters.", self.INK, "#E5D8F9", 10
        ).pack(anchor="w", pady=(6, 0))

        form = tk.Frame(content, bg=self.SURFACE, padx=18, pady=16,
                        highlightthickness=1, highlightbackground=self.BORDER)
        form.pack(fill="x", pady=(16, 12))
        for column, section in enumerate(("Sepal", "Petal")):
            form.columnconfigure(column, weight=1, uniform="measurements")
            panel = tk.Frame(form, bg="#FAF8FD", padx=12, pady=12)
            panel.grid(row=0, column=column, sticky="nsew", padx=5)
            self.label(panel, section, "#FAF8FD", self.ACCENT, 12, "bold").pack(anchor="w")
            for field in self.field_names[column * 2 : column * 2 + 2]:
                self.add_field(panel, field)

        actions = tk.Frame(content, bg=self.BACKGROUND)
        actions.pack(fill="x")
        self.button(actions, "Predict species", self.on_predict,
                    self.ACCENT, "#FFFFFF", "#452787").pack(side="left")
        self.button(actions, "Clear", self.clear,
                    "#EAE3F5", self.INK, "#DFD4EF").pack(side="left", padx=8)

        self.result_panel = tk.Frame(content, padx=16, pady=12)
        self.result_panel.pack(fill="x", pady=(14, 0))
        self.result_title = self.label(self.result_panel, "", self.BACKGROUND, self.MUTED, 9, "bold")
        self.result_title.pack(anchor="w")
        self.result_label = self.label(self.result_panel, "", self.BACKGROUND, self.INK, 12, "bold")
        self.result_label.configure(textvariable=self.result)
        self.result_label.pack(anchor="w", pady=(4, 0))

        self.show_result("Prediction", self.HINT, "#EBE3F8", self.ACCENT)
        self.entries[0].focus_set()
        root.update_idletasks()
        root.minsize(root.winfo_reqwidth(), root.winfo_reqheight())

    @staticmethod
    def draw_iris(canvas):
        canvas.create_oval(3, 4, 66, 67, fill="#36254F", outline="")
        canvas.create_line(34, 33, 33, 60, fill="#B4CBAA", width=2)
        canvas.create_polygon(33, 59, 18, 45, 24, 44, 32, 50,
                              fill="#91B18F", smooth=True)
        canvas.create_polygon(33, 56, 48, 42, 48, 47, 40, 53,
                              fill="#C5D9B6", smooth=True)

        canvas.create_polygon(34, 34, 19, 26, 22, 16, 31, 24, 34, 35,
                              fill="#BA99EA", smooth=True)
        canvas.create_polygon(34, 34, 48, 26, 45, 16, 36, 24, 34, 35,
                              fill="#BA99EA", smooth=True)
        canvas.create_polygon(31, 34, 28, 19, 34, 11, 40, 19, 37, 34,
                              fill="#E4D2FF", smooth=True)
        canvas.create_polygon(34, 33, 17, 27, 13, 37, 22, 41, 33, 36,
                              fill="#9976D4", smooth=True)
        canvas.create_polygon(34, 33, 51, 27, 55, 37, 46, 41, 35, 36,
                              fill="#9976D4", smooth=True)
        canvas.create_oval(31, 30, 37, 36, fill="#F6D68E", outline="")

    def label(self, parent, text, background, foreground, size, weight="normal"):
        return tk.Label(parent, text=text, bg=background, fg=foreground,
                        font=(self.family, size, weight), padx=0, pady=0)

    def button(self, parent, text, command, background, foreground, active):
        return tk.Button(
            parent, text=text, command=command, bg=background, fg=foreground,
            activebackground=active, activeforeground=foreground, relief="flat",
            bd=0, highlightthickness=2, highlightbackground=self.BACKGROUND,
            highlightcolor=self.ACCENT, padx=16, pady=8, font=(self.family, 10, "bold"),
            cursor="hand2",
        )

    def add_field(self, panel, field):
        self.label(panel, field, "#FAF8FD", self.INK, 10).pack(anchor="w", pady=(9, 4))
        input_row = tk.Frame(panel, bg=self.SURFACE, padx=8, pady=5,
                             highlightthickness=1, highlightbackground=self.BORDER)
        input_row.pack(fill="x")
        entry = tk.Entry(input_row, width=13, bg=self.SURFACE, fg=self.INK,
                         insertbackground=self.INK, relief="flat", bd=0,
                         highlightthickness=0, font=(self.family, 12))
        entry.pack(side="left", fill="x", expand=True)
        self.label(input_row, "cm", self.SURFACE, self.MUTED, 9).pack(side="right", padx=(6, 0))
        entry.bind("<FocusIn>", lambda event: input_row.configure(highlightbackground=self.ACCENT))
        entry.bind("<FocusOut>", lambda event: input_row.configure(highlightbackground=self.BORDER))
        entry.bind("<Return>", self.on_predict)
        self.entries.append(entry)

    def show_result(self, title, message, background, foreground):
        self.result_panel.configure(bg=background)
        self.result_title.configure(text=title, bg=background, fg=foreground)
        self.result_label.configure(bg=background, fg=foreground)
        self.result.set(message)

    def clear(self):
        for entry in self.entries:
            entry.delete(0, tk.END)
        self.show_result("Prediction", self.HINT, "#EBE3F8", self.ACCENT)
        self.entries[0].focus_set()

    def on_predict(self, event=None):
        measurements = []
        for field, entry in zip(self.field_names, self.entries):
            try:
                value = float(entry.get().strip())
                if not math.isfinite(value) or value <= 0:
                    raise ValueError
            except ValueError:
                self.show_result("Check your input", f"{field} needs a positive number.",
                                 "#FCEBEC", "#8F2731")
                entry.focus_set()
                entry.selection_range(0, tk.END)
                return
            measurements.append(value)

        species = self.predict_species(*measurements)
        self.show_result("Predicted species", species, "#EBE3F8", self.ACCENT)


if __name__ == "__main__":
    def demo_predict_species(sepal_length, sepal_width, petal_length, petal_width):
        return "Setosa"

    root = tk.Tk()
    app = IrisGUI(root, demo_predict_species)
    root.title("Iris Flower Classification - Demo")
    root.mainloop()