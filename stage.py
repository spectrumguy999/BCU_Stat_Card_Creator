from stage_enemy import StageEnemy
from stage_enemy_name_database import enemy_database
from stage_colosseum import StageColosseum
from stage_fever import StageFever
from stage_restriction import *

RARITIES = [
    ("Normal", 32),
    ("Special", 16),
    ("Rare", 8),
    ("Super Rare", 4),
    ("Uber Rare", 2),
    ("Legend Rare", 1),
]


class Stage:

    def __init__(self, data):

        self.id = data["id"]["id"]

        self.name = self.get_name(data["names"])

        self.length = data["len"]

        self.health = data["health"]

        self.max_enemies = data["max"]

        self.enemy_data = data["data"]["datas"]

        self.length = data["len"]
        self.base_hp = data["health"]
        self.enemy_limit = data["max"]

        self.continuable = not data["non_con"]
        self.boss_guard = data["bossGuard"]
        self.money_allowed = data["drop"]

        self.time_limit = data["timeLimit"]
        self.is_dojo = self.time_limit > 0

        self.min_spawn_interval = data["minSpawn"]
        self.max_spawn_interval = data["maxSpawn"]

        limits = data["lim"]

        self.rich_cat_allowed = limits["rich"] == 0
        self.sniper_allowed = limits["sniper"] == 0

        self.first_row_only = limits["line"] == 1

        self.cat_limit = (
            50
            if limits["num"] == 0
            else limits["num"]
        )

        self.min_cost = limits["min"]
        self.max_cost = limits["max"]

        self.score_requirement = limits["score"]

        rare_flags = limits["rare"]

        if rare_flags == 0:

            self.rarity_allowed = {
                name: True
                for name, _ in RARITIES
            }

        else:

            self.rarity_allowed = {}

            for name, bit in RARITIES:

                self.rarity_allowed[name] = bool(
                    rare_flags & bit
                )

        stage_data = data["data"]

        self.colosseum = StageColosseum(
            limits["stageLimit"]
        )

        self.fever = StageFever(data)

    # --------------------
    # Groups
    # --------------------

        self.group_limits = {}

        for group in stage_data["sub"]["data"]:

            value = group["val"]

            self.group_limits[
                value["id"]
            ] = value["max"][0]

    # --------------------
    # Enemies
    # --------------------

        self.enemies = []

        for enemy_data in stage_data["datas"]:

            if enemy_data["enemy"] is None:
                continue

            enemy = StageEnemy(enemy_data)

            enemy.group_limit = self.group_limits.get(
                enemy.group,
                None
            )

            self.enemies.append(enemy)

        self.enemies.reverse()


    def get_name(self, names):

        for entry in names["dat"]:
            if entry["key"] == "en":
                return entry["val"]

        return "Unnamed Stage"

    def has_groups(self):

        return bool(self.group_limits)

    def has_custom_spawn_interval(self):

        return (
            self.min_spawn_interval != 1
            or self.max_spawn_interval != 1
    )


    def has_min_cost(self):

        return self.min_cost > 0


    def has_max_cost(self):

        return self.max_cost > 0


    def has_score_requirement(self):

        return self.score_requirement > 0


    def formatted_rarity_restrictions(self):

        return " | ".join(

            f"{name}: {'Allowed' if allowed else 'Restricted'}"

            for name, allowed
            in self.rarity_allowed.items()
        )

    def get_restrictions(self):

        restrictions = []

        if not self.continuable:

            restrictions.append(
                StageRestriction(
                    "No Continues",
                    NO_CONTINUE
                )
            )

        if self.boss_guard:

            restrictions.append(
                StageRestriction(
                    "Base Barrier",
                    BASE_BARRIER
                )
            )

        if not self.money_allowed:

            restrictions.append(
                StageRestriction(
                    "Cash Drops Disabled",
                    CASH_DISABLED
                )
            )

        if not self.rich_cat_allowed:

            restrictions.append(
                StageRestriction(
                    "Rich Cat Disabled",
                    RICH_CAT
                )
            )

        if not self.sniper_allowed:

            restrictions.append(
                StageRestriction(
                    "Sniper Disabled",
                    SNIPER
                )
            )

        if self.first_row_only:

            restrictions.append(
                StageRestriction(
                    "First Row Only",
                    FIRST_ROW   
                )
            )

        if self.cat_limit != 50:

            restrictions.append(
                StageRestriction(
                    f"Cat Limit {self.cat_limit}",
                    CATLIMIT
                )
            )

        if self.has_min_cost():

            restrictions.append(
                StageRestriction(
                    f"Min Cost {self.min_cost}",
                    MINCOST
                )
            )

        if self.has_max_cost():

            restrictions.append(
                StageRestriction(
                    f"Max Cost {self.max_cost}",
                    MAXCOST
                )
            )

        if any(not allowed for allowed in self.rarity_allowed.values()):

            restrictions.append(
                StageRestriction(
                    self.formatted_rarity_restrictions(),
                    RARITY
                )
            )

        return restrictions




