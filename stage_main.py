import re
import tkinter as tk
from tkinter import ttk
from pathlib import Path

from stage_pack import StagePack
from stage_renderer import StageRenderer


OUTPUT_DIR = Path("output")


class StageCardUI:

    def __init__(self, root, pack):

        self.root = root
        self.pack = pack

        self.root.title("BCU Stage Card Generator")
        self.root.geometry("700x650")
        self.root.minsize(600, 500)

        self.renderer = StageRenderer()

        self.selected_map = None
        self.selected_stage = None

        # This is the list that will actually be rendered.
        # It is deliberately separate from stage.enemies.
        self.selected_enemies = []

        self.build_ui()

        self.populate_maps()


    # =========================================================
    # UI
    # =========================================================

    def build_ui(self):

        main = ttk.Frame(
            self.root,
            padding=15
        )

        main.pack(
            fill="both",
            expand=True
        )

        # -----------------------------------------------------
        # Map
        # -----------------------------------------------------

        ttk.Label(
            main,
            text="Map:"
        ).pack(
            anchor="w"
        )

        self.map_combo = ttk.Combobox(
            main,
            state="readonly"
        )

        self.map_combo.pack(
            fill="x",
            pady=(2, 12)
        )

        self.map_combo.bind(
            "<<ComboboxSelected>>",
            self.on_map_selected
        )

        # -----------------------------------------------------
        # Stage
        # -----------------------------------------------------

        ttk.Label(
            main,
            text="Stage:"
        ).pack(
            anchor="w"
        )

        stage_row = ttk.Frame(main)

        stage_row.pack(
            fill="x",
            pady=(2, 15)
        )

        self.stage_combo = ttk.Combobox(
            stage_row,
            state="readonly"
        )

        self.stage_combo.pack(
            side="left",
            fill="x",
            expand=True
        )

        self.stage_combo.bind(
            "<<ComboboxSelected>>",
            self.on_stage_selected
        )

        self.refresh_button = ttk.Button(
            stage_row,
            text="Refresh",
            command=self.refresh
        )

        self.refresh_button.pack(
            side="left",
            padx=(8, 0)
        )

        # -----------------------------------------------------
        # Enemy section
        # -----------------------------------------------------

        ttk.Label(
            main,
            text="Enemies to render:"
        ).pack(
            anchor="w"
        )

        # Scrollable area
        enemy_container = ttk.Frame(main)

        enemy_container.pack(
            fill="both",
            expand=True,
            pady=(5, 15)
        )

        self.enemy_canvas = tk.Canvas(
            enemy_container,
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            enemy_container,
            orient="vertical",
            command=self.enemy_canvas.yview
        )

        self.enemy_frame = ttk.Frame(
            self.enemy_canvas
        )

        self.enemy_frame.bind(
            "<Configure>",
            lambda event: self.enemy_canvas.configure(
                scrollregion=self.enemy_canvas.bbox("all")
            )
        )

        self.enemy_canvas.create_window(
            (0, 0),
            window=self.enemy_frame,
            anchor="nw"
        )

        self.enemy_canvas.configure(
            yscrollcommand=scrollbar.set
        )

        self.enemy_canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        # -----------------------------------------------------
        # Generate
        # -----------------------------------------------------

        self.generate_button = ttk.Button(
            main,
            text="Generate",
            command=self.generate
        )

        self.generate_button.pack(
            fill="x"
        )

        self.status_label = ttk.Label(
            main,
            text=""
        )

        self.status_label.pack(
            pady=(8, 0)
        )


    # =========================================================
    # Map / Stage selection
    # =========================================================

    def populate_maps(self):

        self.map_combo["values"] = [
            stage_map.name
            for stage_map in self.pack.maps
        ]

        if self.pack.maps:

            self.map_combo.current(0)

            self.on_map_selected()


    def on_map_selected(self, event=None):

        index = self.map_combo.current()

        if index < 0:
            return

        self.selected_map = self.pack.maps[index]

        self.stage_combo["values"] = [
            stage.name
            for stage in self.selected_map.stages
        ]

        if self.selected_map.stages:

            self.stage_combo.current(0)

            self.on_stage_selected()

        else:

            self.selected_stage = None
            self.selected_enemies = []

            self.refresh_enemy_list()


    def on_stage_selected(self, event=None):

        index = self.stage_combo.current()

        if index < 0:
            return

        self.selected_stage = (
            self.selected_map.stages[index]
        )

        # Make a copy.
        self.selected_enemies = list(
            self.selected_stage.enemies
        )

        self.refresh_enemy_list()

        self.status_label.config(
            text=""
        )

    def refresh(self):

        if self.selected_stage is None:
            return

        self.selected_enemies = list(
            self.selected_stage.enemies
        )

        self.refresh_enemy_list()

        self.status_label.config(
            text="Enemy list refreshed."
        )


    # =========================================================
    # Enemy list
    # =========================================================

    def refresh_enemy_list(self):

        for widget in self.enemy_frame.winfo_children():
            widget.destroy()

        if not self.selected_stage:

            ttk.Label(
                self.enemy_frame,
                text="No stage selected."
            ).pack(
                padx=5,
                pady=5,
                anchor="w"
            )

            return

        if not self.selected_enemies:

            ttk.Label(
                self.enemy_frame,
                text="No enemies will be rendered."
            ).pack(
                padx=5,
                pady=5,
                anchor="w"
            )

            return

        for index, enemy in enumerate(
            self.selected_enemies
        ):

            self.create_enemy_row(
                index,
                enemy
            )


    def create_enemy_row(self, index, enemy):

        row = ttk.Frame(
            self.enemy_frame
        )

        row.pack(
            fill="x",
            pady=2
        )

        text = (
            f"{enemy.name}"
            f"    × {enemy.amount_text()}"
        )

        if enemy.is_boss:
            text = "★ " + text

        label = ttk.Label(
            row,
            text=text
        )

        label.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(5, 10)
        )

        remove_button = ttk.Button(
            row,
            text="X",
            width=3,
            command=lambda e=enemy:
                self.remove_enemy(e)
        )

        remove_button.pack(
            side="right"
        )


    def remove_enemy(self, enemy):

        if enemy in self.selected_enemies:

            self.selected_enemies.remove(
                enemy
            )

            self.refresh_enemy_list()


    # =========================================================
    # Generation
    # =========================================================

    def generate(self):

        if self.selected_map is None:
            return

        if self.selected_stage is None:
            return

        OUTPUT_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        image = self.renderer.render(
            self.selected_stage,
            self.selected_map,
            enemies=self.selected_enemies
        )

        filename = self.safe_filename(
            self.selected_stage.name
        )

        output_path = (
            OUTPUT_DIR /
            f"{filename}.png"
        )

        image.save(
            output_path
        )

        self.status_label.config(
            text=f"Generated: {output_path}"
        )


    # =========================================================
    # Helpers
    # =========================================================

    @staticmethod
    def safe_filename(name):

        name = re.sub(
            r'[<>:"/\\|?*]',
            "_",
            name
        )

        return name.strip()


# =============================================================
# Main
# =============================================================

if __name__ == "__main__":

    pack = StagePack(
        "pack.json"
    )

    pack.load()

    root = tk.Tk()

    app = StageCardUI(
        root,
        pack
    )

    root.mainloop()