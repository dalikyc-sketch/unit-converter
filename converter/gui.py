"""Графический интерфейс конвертера (Tkinter).

Запуск: python -m converter.gui
"""
import tkinter as tk
from tkinter import ttk

from converter import __version__
from converter.gui_logic import (category_names, convert_text, default_pair,
                                 label_to_unit, unit_label, units_of)

BG = "#f4f6fb"
CARD = "#ffffff"
ACCENT = "#3b5bdb"
TEXT = "#1f2430"
MUTED = "#6b7280"
ERROR = "#c92a2a"


class ConverterApp:
    def __init__(self, root):
        self.root = root
        root.title("Конвертер единиц")
        root.configure(bg=BG)
        root.minsize(520, 430)

        style = ttk.Style(root)
        style.theme_use("clam")
        style.configure("TFrame", background=BG)
        style.configure("Card.TFrame", background=CARD)
        style.configure("TLabel", background=CARD, foreground=TEXT, font=("Segoe UI", 10))
        style.configure("Title.TLabel", background=BG, foreground=TEXT, font=("Segoe UI", 18, "bold"))
        style.configure("Muted.TLabel", background=BG, foreground=MUTED, font=("Segoe UI", 9))
        style.configure("Cat.Toolbutton", background=BG, foreground=TEXT,
                        font=("Segoe UI", 10), padding=(10, 6))
        style.map("Cat.Toolbutton",
                  background=[("selected", ACCENT), ("active", "#dbe4ff")],
                  foreground=[("selected", "#ffffff")])
        style.configure("TCombobox", padding=6)
        style.configure("Swap.TButton", font=("Segoe UI", 11), padding=(10, 4))

        outer = ttk.Frame(root, padding=20)
        outer.pack(fill="both", expand=True)

        ttk.Label(outer, text="Конвертер единиц", style="Title.TLabel").pack(anchor="w")
        ttk.Label(outer, text="Выберите категорию, введите число и единицы",
                  style="Muted.TLabel").pack(anchor="w", pady=(0, 12))

        # Категории - кнопки-переключатели
        cats = ttk.Frame(outer)
        cats.pack(fill="x", pady=(0, 12))
        self.category = tk.StringVar(value=category_names()[0])
        for i, name in enumerate(category_names()):
            rb = ttk.Radiobutton(cats, text=name, value=name, variable=self.category,
                                 style="Cat.Toolbutton", command=self.on_category)
            rb.grid(row=i // 3, column=i % 3, sticky="ew", padx=3, pady=3)
        for c in range(3):
            cats.columnconfigure(c, weight=1)

        # Карточка с вводом
        card = ttk.Frame(outer, style="Card.TFrame", padding=16)
        card.pack(fill="both", expand=True)
        card.columnconfigure(0, weight=1)

        ttk.Label(card, text="Значение").grid(row=0, column=0, sticky="w")
        self.value = tk.StringVar(value="1")
        entry = tk.Entry(card, textvariable=self.value, font=("Segoe UI", 16),
                         relief="solid", bd=1, highlightthickness=0)
        entry.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(2, 10), ipady=4)
        entry.focus_set()

        ttk.Label(card, text="Из").grid(row=2, column=0, sticky="w")
        self.from_box = ttk.Combobox(card, state="readonly", font=("Segoe UI", 11))
        self.from_box.grid(row=3, column=0, sticky="ew", pady=(2, 6))
        ttk.Button(card, text="⇅", width=3, style="Swap.TButton",
                   command=self.swap).grid(row=3, column=1, rowspan=3, padx=(8, 0))

        ttk.Label(card, text="В").grid(row=4, column=0, sticky="w")
        self.to_box = ttk.Combobox(card, state="readonly", font=("Segoe UI", 11))
        self.to_box.grid(row=5, column=0, sticky="ew", pady=(2, 12))

        self.result = tk.Label(card, text="", font=("Segoe UI", 17, "bold"),
                               bg=CARD, fg=ACCENT, anchor="w", justify="left", wraplength=440)
        self.result.grid(row=6, column=0, columnspan=2, sticky="ew")

        ttk.Label(outer, text=f"Версия {__version__}", style="Muted.TLabel").pack(anchor="e", pady=(8, 0))

        # Пересчёт при любом изменении
        self.value.trace_add("write", lambda *_: self.update())
        self.from_box.bind("<<ComboboxSelected>>", lambda _e: self.update())
        self.to_box.bind("<<ComboboxSelected>>", lambda _e: self.update())
        root.bind("<Escape>", lambda _e: root.destroy())

        self.on_category()

    def on_category(self):
        category = self.category.get()
        labels = [unit_label(u) for u in units_of(category)]
        self.from_box["values"] = labels
        self.to_box["values"] = labels
        src, dst = default_pair(category)
        self.from_box.set(unit_label(src))
        self.to_box.set(unit_label(dst))
        self.update()

    def swap(self):
        a, b = self.from_box.get(), self.to_box.get()
        self.from_box.set(b)
        self.to_box.set(a)
        self.update()

    def update(self):
        ok, text = convert_text(self.category.get(), self.value.get(),
                                label_to_unit(self.from_box.get()),
                                label_to_unit(self.to_box.get()))
        self.result.configure(text=text, fg=ACCENT if ok else ERROR)


def main():
    root = tk.Tk()
    ConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
