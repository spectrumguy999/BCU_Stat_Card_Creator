from pathlib import Path
from PIL import Image, ImageDraw, ImageFont 
#ignore this error


class CardRenderer:

    # do not change card_width
    CARD_WIDTH = 900

    #Some configuration stuff.
    PADDING = 25
    SECTION_SPACING = 20
    HEADER_HEIGHT = 70
    ART_SIZE = 260
    STAT_HEIGHT = 58
    STAT_START_HEIGHT = 53
    ABILITY_ROW_HEIGHT = 48
    DESCRIPTION_PADDING = 15 #unused
    DESCRIPTION_TOP_MARGIN = 32
    ICON_SIZE = 41 #unused
    ICON_PADDING = 6
    HEADER_FONT_SIZE = 36
    STAT_FONT_SIZE = 27
    ABILITY_FONT_SIZE = 24
    DESCRIPTION_FONT_SIZE = 28
    ABILITY_PAIR_CHARACTER_LIMIT = 50
    STAT_LABEL_OFFSET = 100
    LEFT_LABEL_X = 320
    LEFT_VALUE_X = LEFT_LABEL_X + STAT_LABEL_OFFSET
    RIGHT_LABEL_X = 610
    RIGHT_VALUE_X = RIGHT_LABEL_X + STAT_LABEL_OFFSET
    BORDER_SIZE = 5

    def __init__(self):

        self.asset_path = Path("assets")

        self.background_name = "default"

        self.icon_path = (
            self.asset_path /
            "icons" /
            "default.png"
        )

        self.trait_icon_path = (
            self.asset_path /
            "traiticons" /
            "default.png"
        )

        self.font_path = (
        self.asset_path /
        "fonts"
        )

        font_file = self.font_path / "BombardierRegular.ttf" #changes this to change font

        try:

            self.header_font = ImageFont.truetype(
                font_file,
                self.HEADER_FONT_SIZE
            )

            self.stat_font = ImageFont.truetype(
                font_file,
                self.STAT_FONT_SIZE
            )

            self.ability_font = ImageFont.truetype(
                font_file,
                self.ABILITY_FONT_SIZE
            )

            self.description_font = ImageFont.truetype(
                font_file,
                self.DESCRIPTION_FONT_SIZE
            )

        except:

            self.header_font = ImageFont.load_default()
            self.stat_font = ImageFont.load_default()
            self.ability_font = ImageFont.load_default()
            self.description_font = ImageFont.load_default()
    
    def create_background(self, height):

        path = (
            self.asset_path
            / "backgrounds"
            / f"{self.background_name}.png"
        )

        background = Image.open(path).convert("RGBA")

        background = background.crop(
            (
                0,
                0,
                self.CARD_WIDTH,
                height
            )
        )

        return background
    
    def calculate_height(self, enemy, ignore_self_destruct=False):

        ability_height = (
            self.calculate_ability_rows(enemy, ignore_self_destruct)
            * self.ABILITY_ROW_HEIGHT
        )

        description_lines = len(
            enemy.formatted_description().splitlines()
        )

        description_height = (
            description_lines
            * (self.DESCRIPTION_FONT_SIZE + 6)
            + self.PADDING
        )

        return (
            self.HEADER_HEIGHT
            + self.ART_SIZE
            + self.SECTION_SPACING
            + ability_height
            + self.SECTION_SPACING
            + description_height
            + self.PADDING
        )

    def calculate_ability_rows(self, enemy, ignore_self_destruct=False):

        abilities = enemy.abilities

        if ignore_self_destruct:
            abilities = [
                ability for ability in abilities
                if ability.icon_key.lower() != "self_destruct"
            ]

        rows = 0
        i = 0

        while i < len(abilities):

            rows += 1

            if (
                i + 1 < len(abilities)
                and
                len(abilities[i].text)
                + len(abilities[i + 1].text)
                <= self.ABILITY_PAIR_CHARACTER_LIMIT
            ):
                i += 2
            else:
                i += 1

        return rows
    
    def draw_layout(self, draw, enemy, height):

        y = self.HEADER_HEIGHT

        draw.line(
            (0, y, self.CARD_WIDTH, y),
            fill="white"
        )

        y += self.ART_SIZE

        draw.line(
            (0, y, self.CARD_WIDTH, y),
            fill="white"
        )

        ability_height = (
            self.calculate_ability_rows(enemy)
            * self.ABILITY_ROW_HEIGHT
        )

        y += ability_height

        draw.line(
            (0, y, self.CARD_WIDTH, y),
            fill="white"
)

    def render(self, enemy, ignore_self_destruct=False):

        height = self.calculate_height(enemy, ignore_self_destruct)

        # Create the normal 900px-wide card
        card = self.create_background(height)

        draw = ImageDraw.Draw(card)

        self.draw_header(draw, card, enemy)

        self.draw_artwork(draw, card)

        self.draw_stats(draw, enemy, card)

        self.draw_abilities(
            draw,
            card,
            enemy,
            ignore_self_destruct
        )

        description_y = (
            self.HEADER_HEIGHT +
            self.ART_SIZE +
            self.SECTION_SPACING +
            self.calculate_ability_rows(enemy, ignore_self_destruct)
                * self.ABILITY_ROW_HEIGHT +
            self.SECTION_SPACING +
            self.DESCRIPTION_TOP_MARGIN
        )

        self.draw_description(
            draw,
            enemy,
            description_y
        )

        # Create final image with 10px black border
        image = Image.new(
            "RGBA",
            (
                self.CARD_WIDTH + self.BORDER_SIZE * 2,
                height + self.BORDER_SIZE * 2
            ),
            "black"
        )

        image.alpha_composite(
            card,
            (
                self.BORDER_SIZE,
                self.BORDER_SIZE
            )
        )

        output_folder = Path("output")
        output_folder.mkdir(exist_ok=True)

        image.save(
            output_folder / f"{enemy.index:04}.png"
        )
    
    def draw_text(
        self,
        draw,
        x,
        y,
        text,
        font=None,
        fill="white"
    ):

        if font is None:
            font = self.stat_font

        draw.text(
            (x, y),
            str(text),
            font=font,
            fill=fill,
            stroke_width=2,
            stroke_fill="black"
        )

    def draw_stat(
        self,
        draw,
        label_x,
        value_x,
        y,
        label,
        value
    ):

        self.draw_text(
            draw,
            label_x,
            y,
            f"{label}:"
        )

        self.draw_text(
            draw,
            value_x,
            y,
            str(value)
        )

    def draw_header(
        self,
        draw,
        image,
        enemy
    ):

        self.draw_text(
            draw,
            20,
            18,
            enemy.name,
            self.header_font
        )

        self.draw_text(
            draw,
            800,
            18,
            f"#{enemy.index}",
            self.header_font
        )

        x = 18

        for trait in enemy.traits:

            icon = self.get_trait_icon(trait)

            image.alpha_composite(
                icon,
                (x, 60)

            )

            x += 45
        
    def draw_artwork(self, draw, image):

        draw.rectangle(
            (
                20,
                110,
                280,
                370
            ),
            outline="white",
            width=2
        )
    
    def draw_stats(
        self,
        draw,
        enemy,
        image
    ):

        left_label = self.LEFT_LABEL_X
        left_value = self.LEFT_VALUE_X

        right_label = self.RIGHT_LABEL_X
        right_value = self.RIGHT_VALUE_X

        y = self.STAT_START_HEIGHT
        step = self.STAT_HEIGHT

        left_stats = [
            ("HP", enemy.hp),
            ("Damage", enemy.short_damage_string),
            ("DPS", enemy.dps_string),
            ("Speed", enemy.speed),
            ("Range", enemy.formatted_range()),
        ]

        right_stats = [
            ("KB", enemy.kb),
            ("", ""),
            ("Drop", enemy.drop),
            ("Atk Freq", enemy.attack_frequency_string),
            ("Attack", enemy.attack_type_string),
        ]

        y += self.STAT_HEIGHT

        current_y = y

        for (llabel, lvalue), (rlabel, rvalue) in zip(left_stats, right_stats):

            self.draw_stat(
                draw,
                left_label,
                left_value,
                y,
                llabel,
                lvalue
            )

            if rlabel == "Attack":

                self.draw_text(
                    draw,
                    right_label,
                    y,
                    "Attack:",
                    self.stat_font
                )

                self.draw_attack_type(
                    image,
                    rvalue,
                    right_value,
                    y
                )

            elif rlabel:

                self.draw_stat(
                    draw,
                    right_label,
                    right_value,
                    y,
                    rlabel,
                    rvalue
                )

            draw.line(
                (
                    left_label,
                    y + step - 24,
                    self.CARD_WIDTH - 20,
                    y + step - 24
                ),
                fill="#3C3C3C"
            )

            y += step



    def draw_description(
        self,
        draw,
        enemy,
        y
    ):

        for paragraph in enemy.formatted_description().splitlines():

            y = self.draw_wrapped_text(
                draw,
                paragraph,
                20,
                y,
                self.description_font,
                self.CARD_WIDTH - 40
            )

            y += 4

    def process_icon(self, icon):

        icon = icon.convert("RGBA")

        alpha = icon.getchannel("A")

        alpha = alpha.point(
            lambda a: min(255, int(a * 1.5))
        )

        icon.putalpha(alpha)

        return icon

    def get_trait_icon(
        self,
        trait
    ):

        path = (
            self.asset_path
            / "traiticons"
            / f"{trait}.png"
        )

        if not path.exists():

            path = (
                self.asset_path
                / "traiticons"
                / "default.png"
            )

        icon = Image.open(path)

        return self.process_icon(icon)
    
    def draw_abilities(self, draw, image, enemy, ignore_self_destruct=False):

        abilities = enemy.abilities

        if ignore_self_destruct:
            abilities = [
                ability for ability in abilities
                if ability.icon_key.lower() != "self_destruct"
            ]   

        y = (
            self.HEADER_HEIGHT
            + self.ART_SIZE
            + self.SECTION_SPACING
            + 50
        )

        left_x = 20
        right_x = 470

        i = 0

        while i < len(abilities):

            ability = abilities[i]

            self.draw_single_ability(
                draw,
                image,
                ability,
                left_x,
                y
            )

            if i + 1 < len(abilities):

                other = abilities[i + 1]

                if (
                    len(ability.text)
                    + len(other.text)
                ) <= self.ABILITY_PAIR_CHARACTER_LIMIT:

                    self.draw_single_ability(
                        draw,
                        image,
                        other,
                        right_x,
                        y
                    )

                    i += 2

                else:

                    i += 1

            else:

                i += 1

            y += self.ABILITY_ROW_HEIGHT
    
    def draw_single_ability(
        self,
        draw,
        image,
        ability,
        x,
        y
    ):

        icon = self.get_ability_icon(ability)

        image.alpha_composite(
            icon,
            (x, y)
        )

        self.draw_text(
            draw,
            x + 48,
            y + 8,
            ability.text,
            self.ability_font
        )

    def get_ability_icon(self, ability):

        filename = ability.icon_key

        if ability.icon_state != "default":
            filename += f"_{ability.icon_state}"

        path = (
            self.asset_path
            / "icons"
            / f"{filename}.png"
        )

        if not path.exists():

            path = (
                self.asset_path
                / "icons"
                / "default.png"
            )

        icon = Image.open(path)

        return self.process_icon(icon)

        return Image.open(path).convert("RGBA")
    
    def wrap_text(self, draw, text, font, max_width):

        words = text.split()

        lines = []
        current = ""

        for word in words:

            test = word if current == "" else current + " " + word

            if draw.textlength(test, font=font) <= max_width:
                current = test
            else:
                lines.append(current)
                current = word

        if current:
            lines.append(current)

        return lines
    
    def draw_wrapped_text(
        self,
        draw,
        text,
        x,
        y,
        font,
        max_width,
        fill="white"
    ):

        lines = self.wrap_text(
            draw,
            text,
            font,
            max_width
        )

        line_height = (
            self.DESCRIPTION_FONT_SIZE
            + 6
        )

        for line in lines:

            draw.text(
                (x, y),
                line,
                font=font,
                fill=fill,
                stroke_width=2,
                stroke_fill="black"
            )

            y += line_height

        return y
    
    def draw_attack_icon(
        self,
        image,
        attack_type,
        x,
        y
    ):

        filename = (
            "area.png"
            if attack_type == "Area"
            else "single.png"
        )

        path = (
            self.asset_path
            / "icons"
            / filename
        )

        if not path.exists():

            path = (
                self.asset_path
                / "icons"
                / "default.png"
            )

        icon = Image.open(path).convert("RGBA")

        image.alpha_composite(
            icon,
            (x, y - 2),
            icon
        )

    def draw_attack_type(
        self,
        image,
        attack_type,
        x,
        y
    ):

        filename = {
            "Single": "attack_single.png",
            "Area": "attack_area.png",
            "Area + Single": "attack_both.png",
        }.get(
            attack_type,
            "default.png"
        )

        path = (
            self.asset_path
            / "icons"
            / filename
        )

        if not path.exists():

            path = (
                self.asset_path
                / "icons"
                / "default.png"
            )

        icon = Image.open(path).convert("RGBA")

        image.alpha_composite(
            icon,
            (x - 12, y - 12), # this determines the position of the area/single target icon
        )
  