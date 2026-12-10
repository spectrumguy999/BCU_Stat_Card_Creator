from pathlib import Path
from stage_enemy import *
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont


class StageRenderer:

    WIDTH = 1100

    HEADER_HEIGHT = 80

    PANEL_HEIGHT = 34

    LEFT_WIDTH = 260
    RIGHT_WIDTH = 260

    ROW_SPACING = 8

    PADDING = 20

    INFO_HEIGHT = 90

    SECTION_TITLE_HEIGHT = 30

    LINE_HEIGHT = 26

    BOTTOM_PADDING = 40

    TABLE_HEADER_HEIGHT = 34
    ENEMY_ROW_HEIGHT = 36


    def __init__(self):

        self.font_title = ImageFont.truetype(
            "assets/fonts/BombardierRegular.ttf",
            28
        )

        self.font = ImageFont.truetype(
            "assets/fonts/BombardierRegular.ttf",
            20
        )

        self.font_small = ImageFont.truetype(
            "assets/fonts/BombardierRegular.ttf",
            18
        )

        self.font_big = ImageFont.truetype(
            "assets/fonts/BombardierRegular.ttf",
            24
        )

        self.crown = Image.open(
            "assets/enemyicon/crown.png"
        ).convert("RGBA")

        self.boss_icon = Image.open(
            "assets/enemyicon/boss.png"
        ).convert("RGBA")

        self.boss_icon = self.boss_icon.resize(
            (20, 20),
            Image.Resampling.LANCZOS
        )


    def render(self, stage, stage_map, enemies=None):

        if enemies is None:
            enemies = stage.enemies

        height = (
            self.HEADER_HEIGHT +
            self.INFO_HEIGHT +
            self.restriction_height(stage) +
            self.colosseum_height(stage) +
            self.fever_height(stage) +
            self.enemy_table_height(stage, enemies) +
            self.BOTTOM_PADDING
        )

        image = Image.new(
            "RGB",
            (self.WIDTH, height),
            (42, 42, 42)
        )

        draw = ImageDraw.Draw(image)

        self.draw_header(draw, image, stage, stage_map)

        current_y = self.draw_basic_info(
            draw,
            stage,
            image
        )

        if stage.colosseum.is_enabled:

            current_y = self.draw_colosseum(
                draw,
                stage,
                current_y
            )

        if stage.fever.is_enabled:

            current_y = self.draw_fever(
                draw,
                stage,
                current_y
            )

        current_y = self.draw_enemy_table(
            draw,
            image,
            stage,
            enemies,
            current_y
        )

        return image

    def draw_header(
        self,
        draw,
        image,
        stage,
        stage_map
    ):

        x = self.PADDING

        y = self.PADDING

        title = f"{stage_map.name} — {stage.name}"

        draw.text(
            (x, y),
            title,
            fill="white",
            font=self.font_title
        )

        tag_x = self.WIDTH - self.PADDING

        if stage.colosseum.is_enabled:

            box = "[Colosseum]"

            w = draw.textlength(
                box,
                font=self.font_small
            )

            tag_x -= w

            draw.text(
                (tag_x, y),
                box,
                fill="orange",
                font=self.font_small
            )

            tag_x -= 20

        if stage.fever.is_enabled:

            box = "[Fever]"

            w = draw.textlength(
                box,
                font=self.font_small
            )

            tag_x -= w

            draw.text(
                (tag_x, y),
                box,
                fill="orange",
                font=self.font_small
            )

            tag_x -= 20

        if stage.is_dojo:

            box = "[Dojo]"

            w = draw.textlength(
                box,
                font=self.font_small
            )

            tag_x -= w

            draw.text(
                (tag_x, y),
                box,
                fill="orange",
                font=self.font_small
            )

        y += 40

        x = self.PADDING

        x = 20
        y = 60

        for index, value in enumerate(stage_map.star_magnifications, start=1):

            draw.text(
                (x, y),
                str(index),
                font=self.font,
                fill="white",
            )

            image.paste(
                self.crown,
                (x + 15, y + -2),
                self.crown
            )

            draw.text(
                (x + 40, y),
                f"{value}%",
                font=self.font,
                fill="white",
            )

            x += 120

            cost = (
            f"Cost: Chapter "
            f"{stage_map.chapter_cost}"
        )

        w = draw.textlength(
            cost,
            font=self.font
        )

        draw.text(
            (
                self.WIDTH
                - self.PADDING
                - w,
                y
            ),
            cost,
            fill="white",
            font=self.font
        )

    def draw_panel(
        self,
        draw,
        x,
        y,
        label,
        value
    ):

        draw.rounded_rectangle(
            (
                x,
                y,
                x + self.LEFT_WIDTH,
                y + self.PANEL_HEIGHT
            ),
            radius=6,
            fill=(65, 65, 65)
        )

        draw.rounded_rectangle(
            (
                x + self.LEFT_WIDTH,
                y,
                x + self.LEFT_WIDTH + self.RIGHT_WIDTH,
                y + self.PANEL_HEIGHT
            ),
            radius=6,
            fill=(95, 95, 95)
        )

        draw.text(
            (x + 10, y + 10),
            label,
            fill="white",
            font=self.font_small
        )

        draw.text(
            (
                x + self.LEFT_WIDTH + 10,
                y + 10
            ),
            str(value),
            fill="white",
            font=self.font_small
        )

    def draw_basic_info(self, draw, stage, image):

        left = 20
        top = 110
        current_y = top + 95

        self.draw_panel(
            draw,
            left,
            top,
            "Base HP" if not stage.is_dojo else "Time Limit",
            f"{stage.base_hp:,}"
            if not stage.is_dojo
            else f"{stage.time_limit} Minute"
        )

        if stage.is_dojo:

            self.draw_panel(
                draw,
                560,
                top,
                "Score Requirement",
                stage.score_requirement
            )

        self.draw_panel(
            draw,
            left,
            top + 45,
            "Stage Length",
            str(stage.length)
        )

        self.draw_panel(
            draw,
            560,
            top + 45,
            "Enemy Limit",
            str(stage.enemy_limit)
        )

        restrictions = stage.get_restrictions()

        draw.text(
            (20, current_y),
            "Restrictions",
            font=self.font_big,
            fill="#B29BFF"
        )

        if not restrictions:

            draw.text(
                (30, current_y + 35),
                "None",
                font=self.font,
                fill=(180, 180, 180)
            )

            current_y += 70

        else:

            current_y += 35

            x = 30
            y = current_y

            spacing_x = 20
            spacing_y = 30

            for restriction in restrictions:

                icon = self.load_optional_icon(
                    restriction.icon
                )

                icon_width = 0

                text_width = draw.textlength(
                restriction.text,
                font=self.font
            )

                total_width = icon_width + text_width + spacing_x

                # Wrap BEFORE drawing
                if x + total_width > self.WIDTH - 50:
                    x = 30
                    y += spacing_y

                if icon:
                    image.paste(
                        icon,
                        (x, y),
                        icon
                    )

                draw.text(
                    (x + icon_width, y),
                    restriction.text,
                    font=self.font,
                    fill="white"
                )

                x += total_width

                current_y = y + 40

        return current_y

    def restriction_height(self, stage):

        restrictions = stage.get_restrictions()

        # Title + "None"
        if not restrictions:
            return 70

        dummy = Image.new("RGB", (1, 1))
        draw = ImageDraw.Draw(dummy)

        x = 30
        rows = 1

        spacing_x = 20

        for restriction in restrictions:

            icon_width = 0

            if restriction.icon:
                icon_width = 22

            text_width = draw.textlength(
                restriction.text,
                font=self.font
            )

            total = icon_width + text_width + spacing_x

            if x + total > self.WIDTH - 50:

                rows += 1
                x = 30

            x += total

        return (
            35 +              # Restrictions title
            rows * 30 +       # Restriction lines
            10                # Small safety gap
        )

    def load_optional_icon(self, filename):

        if filename is None:
            return None

        path = Path(
            "assets/restrictionicon"
        ) / filename

        if not path.exists():
            return None

        return Image.open(path).convert("RGBA")

    def colosseum_height(self, stage):

        if not stage.colosseum.is_enabled:
            return 0

        rows = stage.colosseum.get_display_rows()

        visual_rows = (len(rows) + 1) // 2

        return (
            self.SECTION_TITLE_HEIGHT +
            5 +
            visual_rows * 45
        )

    def draw_colosseum(
        self,
        draw,
        stage,
        y
    ):

        draw.text(
            (20, y),
            "Colosseum Rules",
            font=self.font_big,
            fill="#B29BFF"
        )

        y += 35

        rows = stage.colosseum.get_display_rows()

        left_x = 20
        right_x = 560

        for index, (label, value) in enumerate(rows):

            x = left_x if index % 2 == 0 else right_x

            self.draw_panel(
                draw,
                x,
                y,
                label,
                value
            )

            if index % 2 == 1:
                y += 45

        if len(rows) % 2 == 1:
            y += 45

        return y

    def fever_height(self, stage):

        if not stage.fever.is_enabled:
            return 0

        rows = stage.fever.get_display_rows()

        visual_rows = (len(rows) + 1) // 2

        return (
            self.SECTION_TITLE_HEIGHT +
            5 +
            visual_rows * 45
        )

    def draw_fever(
        self,
        draw,
        stage,
        y
    ):

        draw.text(
            (20, y),
            "Fever Rules",
            font=self.font_big,
            fill="#FF9B9B"
        )

        y += 35

        rows = stage.fever.get_display_rows()

        left_x = 20
        right_x = 560

        for index, (label, value) in enumerate(rows):

            x = left_x if index % 2 == 0 else right_x

            self.draw_panel(
                draw,
                x,
                y,
                label,
                value
            )

            if index % 2 == 1:
                y += 45

        if len(rows) % 2 == 1:
            y += 45

        return y

    def enemy_table_height(self, stage, enemies):

        if enemies is None:
            enemies = enemies

        return (
            35 +                         # "Enemies" title
            self.TABLE_HEADER_HEIGHT +   # Header
            len(enemies) * self.ENEMY_ROW_HEIGHT +
            10                           # Bottom breathing room
        )

    def load_enemy_icon(self, enemy):

        path = (
            Path("assets/enemyicon")
            / enemy.pack
            / f"{enemy.enemy_id:03}.png"
        )

        if not path.exists():

            path = (
                Path("assets/enemyicon")
                / "default.png"
            )

        return Image.open(path).convert("RGBA")

    def enemy_columns(self, stage, enemies=None):

        if enemies is None:
            enemies = stage.enemies

        columns = [

            ("Enemy", 270),
            ("HP / ATK", 95),
            ("Amount", 70),
            ("Castle", 75),
            ("Spawn", 90),
            ("Respawn", 90),
        ]

        if any(e.kill_count > 0 for e in enemies):
            columns.append(("Kill", 70))

        if stage.has_groups():
            columns.append(("Group", 90))

        if stage.is_dojo:
            columns.append(("Score", 70))

        return columns

    def draw_enemy_table(
        self,
        draw,
        image,
        stage,
        enemies,
        y
    ):

        draw.text(
            (20, y),
            "Enemies",
            font=self.font_big,
            fill="#B29BFF"
        )

        y += 35

        columns = self.enemy_columns(stage, enemies)

        x = 20

        #
        # Header
        #

        for title, width in columns:

            draw.rounded_rectangle(
                (
                    x,
                    y,
                    x + width,
                    y + self.TABLE_HEADER_HEIGHT
                ),
                radius=5,
                fill=(70,70,70)
            )

            draw.text(
                (x+8, y+8),
                title,
                font=self.font_small,
                fill="white"
            )

            x += width

        y += self.TABLE_HEADER_HEIGHT

        #
        # Rows
        #

        for index, enemy in enumerate(enemies):

            bg = (
                58,58,58
            ) if index % 2 == 0 else (
                49,49,49
            )

            draw.rectangle(
                (
                    20,
                    y,
                    self.WIDTH-20,
                    y+self.ENEMY_ROW_HEIGHT
                ),
                fill=bg
            )

            self.draw_enemy_row(
                draw,
                image,
                stage,
                enemy,
                y
            )

            y += self.ENEMY_ROW_HEIGHT

        return y

    def draw_enemy_row(
        self,
        draw,
        image,
        stage,
        enemy,
        y
    ):

        columns = self.enemy_columns(stage)

        x = 20

        #
        # Enemy column
        #

        icon = self.load_enemy_icon(enemy)

        image.paste(
            icon,
            (x+4, y+2),
            icon
        )

        name = enemy.name

        #
        # Dynamic shortening
        #

        name = enemy.name

        name_x = x + 94

        if enemy.is_boss:
            name_x += 26

        name_width = columns[0][1] - (
            name_x - x
        ) - 10

        while (
            draw.textlength(
                name,
                font=self.font_small
            ) > name_width
            and len(name) > 4
        ):

            name = name[:-1]

        if name != enemy.name:
            name += "..."

        #
        # Boss icon
        #

        if enemy.is_boss:

            image.paste(
                self.boss_icon,
                (x + 94, y + 5),
                self.boss_icon
            )

        draw.text(
            (name_x, y + 8),
            name,
            font=self.font_small,
            fill="white"
        )

        x += columns[0][1]

        #
        # HP/ATK
        #

        draw.text(
            (x + 6, y + 8),
            enemy.magnification_text(),
            font=self.font_small,
            fill="white"
        )

        x += columns[1][1]

        amount = enemy.amount_text()

        amount_width = draw.textlength(
            amount,
            font=self.font_small
        )

        draw.text(
            (
                x + (columns[2][1] - amount_width) / 2,
                y + 8
            ),
            amount,
            font=self.font_small,
            fill="white"
        )

        x += columns[2][1]

        draw.text(
            (x+6,y+8),
            f"{enemy.castle_hp_text()}",
            font=self.font_small,
            fill="white"
        )

        x += columns[3][1]

        draw.text(
            (x+6,y+8),
            enemy.spawn_text(),
            font=self.font_small,
            fill="white"
        )

        x += columns[4][1]

        draw.text(
            (x+6,y+8),
            enemy.respawn_text(),
            font=self.font_small,
            fill="white"
        )

        x += columns[5][1]

        #
        # Optional columns
        #

        if any(e.kill_count > 0 for e in stage.enemies):

            draw.text(
                (x+6,y+8),
                str(enemy.kill_count),
                font=self.font_small,
                fill="white"
            )

            x += 70

        if stage.has_groups():

            draw.text(
                (x+6,y+8),
                enemy.group_text(),
                font=self.font_small,
                fill="white"
            )

            x += 90

        if stage.is_dojo:

            draw.text(
                (x+6,y+8),
                str(enemy.score),
                font=self.font_small,
                fill="white"
            )