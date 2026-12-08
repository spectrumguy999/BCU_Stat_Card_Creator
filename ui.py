from pathlib import Path
import tkinter as tk
from tkinter import ttk
import os

from card_renderer import CardRenderer


class CardGeneratorUI:

    def __init__(self, pack):

        self.pack = pack
        self.renderer = CardRenderer()

        self.root = tk.Tk()
        self.root.title("BCU Stat Card Generator")
        self.root.geometry("420x250")
        self.root.resizable(False, False)

        self.build_ui()

    def build_ui(self):

        # -----------------------
        # Enemy
        # -----------------------

        tk.Label(
            self.root,
            text="Enemy:"
        ).grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self.enemy_var = tk.StringVar()

        self.enemy_dropdown = ttk.Combobox(
            self.root,
            state="readonly",
            width=35,
            textvariable=self.enemy_var
        )

        self.enemy_dropdown["values"] = [
            f"#{enemy.index}  {enemy.name}"
            for enemy in self.pack.enemies
        ]

        self.enemy_dropdown.current(0)

        self.enemy_dropdown.grid(
            row=0,
            column=1,
            padx=(10, 2),
            pady=10,
            sticky="w"
        )

        self.next_enemy_button = tk.Button(
            self.root,
            text="▶",
            width=3,
            command=self.next_enemy
        )

        self.next_enemy_button.grid(
            row=0,
            column=2,
            padx=(2, 10),
            pady=10
        )

        # -----------------------
        # Attack Frequency
        # -----------------------

        tk.Label(
            self.root,
            text="Attack Frequency:"
        ).grid(row=1, column=0, padx=10, sticky="w")

        self.attack_frequency = tk.StringVar(value="1")

        self.attack_entry = tk.Entry(
            self.root,
            width=10,
            textvariable=self.attack_frequency
        )

        self.attack_entry.grid(
            row=1,
            column=1,
            sticky="w",
            padx=10
        )

        # -----------------------
        # Background
        # -----------------------

        tk.Label(
            self.root,
            text="Background:"
        ).grid(row=2, column=0, padx=10, pady=10, sticky="w")

        backgrounds = sorted([
            file.stem
            for file in Path("assets/backgrounds").glob("*.png")
        ])

        self.background_var = tk.StringVar()

        self.background_dropdown = ttk.Combobox(
            self.root,
            values=backgrounds,
            state="readonly",
            width=20,
            textvariable=self.background_var
        )

        if backgrounds:
            self.background_dropdown.current(0)

        self.background_dropdown.grid(
            row=2,
            column=1,
            sticky="w",
            padx=10
        )

        # -----------------------
        # Auto Generate
        # -----------------------

        self.auto_generate = tk.BooleanVar(value=False)

        tk.Checkbutton(
            self.root,
            text="Auto Generate",
            variable=self.auto_generate
        ).grid(
            row=3,
            column=0,
            columnspan=2,
            padx=10,
            sticky="w"
        )

        # -----------------------
        # Ignore Self Destruct
        # -----------------------

        self.ignore_self_destruct = tk.BooleanVar(value=False)

        tk.Checkbutton(
            self.root,
            text="Ignore Self Destruct",
            variable=self.ignore_self_destruct
        ).grid(
            row=4,
            column=0,
            columnspan=2,
            padx=10,
            sticky="w"
        )

        # -----------------------
        # Generate Button
        # -----------------------

        tk.Button(
            self.root,
            text="Generate Card",
            width=24,
            command=self.generate
        ).grid(
            row=5,
            column=0,
            columnspan=2,
            pady=20
        )

        # -----------------------
        # Auto update callbacks
        # -----------------------

        self.enemy_dropdown.bind(
            "<<ComboboxSelected>>",
            lambda e: self.auto_generate_card()
        )

        self.background_dropdown.bind(
            "<<ComboboxSelected>>",
            lambda e: self.auto_generate_card()
        )

        self.attack_frequency.trace_add(
            "write",
            lambda *args: self.auto_generate_card()
        )

        self.attack_frequency.trace_add(
            "write",
            lambda *args: self.auto_generate_card()
        )

        self.ignore_self_destruct.trace_add(
            "write",
            lambda *args: self.auto_generate_card()
        )

    def auto_generate_card(self):

        if self.auto_generate.get():
            self.generate()

    def generate(self):

        enemy = self.pack.enemies[
            self.enemy_dropdown.current()
        ]

        try:
            attack_frequency = int(
                self.attack_frequency.get()
            )

        except ValueError:

            return

        enemy.set_attack_frequency(
            attack_frequency
        )

        self.renderer.background_name = (
            self.background_var.get()
        )

        # -----------------------------
        # Debug output
        # -----------------------------

        os.system("cls")

        print()

        enemy.print_summary()

        print("\nAbilities:\n")

        for ability in enemy.abilities:

            print(ability)

        print()

        # -----------------------------

        self.renderer.render(
            enemy,
            ignore_self_destruct=self.ignore_self_destruct.get()
        )

    def run(self):

        self.root.mainloop()

    def next_enemy(self):

        current = self.enemy_dropdown.current()

        if current < len(self.pack.enemies) - 1:
            self.enemy_dropdown.current(current + 1)

            if self.auto_generate.get():
                self.generate()

