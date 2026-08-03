# Ability categories

CATEGORY_IMMUNITY = "Immunity"
CATEGORY_PROC = "Proc"
CATEGORY_PASSIVE = "Passive"


class Ability:

    def __init__(
        self,
        code,
        icon_key,
        icon_state,
        text,
        category
    ):
        """
        Generic ability object.

        code        -> Internal BCU identifier
        icon_key    -> Folder/icon name
        icon_state  -> default / positive / negative / etc.
        text        -> Text shown on the stat card
        category    -> Immunity / Proc / Passive / ...
        """

        self.code = code
        self.icon_key = icon_key
        self.icon_state = icon_state
        self.text = text
        self.category = category

    def __str__(self):
        return self.text