from stage_format import format_seconds

RARITY_NAMES = [
    "Normal",
    "Special",
    "Rare",
    "Super Rare",
    "Uber Rare",
    "Legend Rare"
]


class StageColosseum:

    def __init__(self, data):

        self.max_money = data["maxMoney"]

        self.global_cooldown = data["globalCooldown"]

        self.global_cost = data["globalCost"]

        self.max_unit_spawn = data["maxUnitSpawn"]

        self.cooldown_multiplier = (
            data["cooldownMultiplier"]
        )

        self.cost_multiplier = (
            data["costMultiplier"]
        )

        self.rarity_deploy_limit = (
            data["rarityDeployLimit"]
        )

        self.deploy_duplication_times = (
            data["deployDuplicationTimes"]
        )

        self.deploy_duplication_delay = (
            data["deployDuplicationDelay"]
        )

        self.cool_start = (
            data["coolStart"]
        )

        self.cannon_multiplier = (
            data["cannonMultiplier"]
        )

        self.unit_speed_mode = (
            data["unitSpeedOverrideMode"]
        )

        self.unit_speed = (
            data["unitSpeedOverride"]
        )

        self.enemy_speed_mode = (
            data["enemySpeedOverrideMode"]
        )

        self.enemy_speed = (
            data["enemySpeedOverride"]
        )

        self.is_enabled = any([

            self.max_money != 0,

            self.global_cooldown != 0,

            self.global_cost != -1,

            self.max_unit_spawn != -1,

            self.cooldown_multiplier != [100] * 6,

            self.cost_multiplier != [100] * 6,

            self.rarity_deploy_limit != [-1] * 6,

            self.deploy_duplication_times != [0] * 6,

            self.deploy_duplication_delay != [0] * 6,

            self.cool_start,

            self.cannon_multiplier != 100,

            self.unit_speed_mode is not None,

            self.enemy_speed_mode is not None,
        ])

    # --------------------
    # Helpers
    # --------------------

    def has_max_money(self):
        return self.max_money > 0

    def has_global_cooldown(self):
        return self.global_cooldown > 0

    def has_global_cost(self):
        return self.global_cost >= 0

    def has_max_unit_spawn(self):
        return self.max_unit_spawn >= 0

    def has_cannon_multiplier(self):
        return self.cannon_multiplier != 100

    def has_unit_speed_override(self):
        return self.unit_speed_mode is not None

    def has_enemy_speed_override(self):
        return self.enemy_speed_mode is not None

    def get_display_rows(self):

        rows = []

        if self.has_max_money():

            rows.append((
                "Max Money",
                str(self.max_money)
            ))

        if self.has_global_cooldown():

            rows.append((
                "Global Cooldown",
                format_seconds(
                    self.global_cooldown
                )
            ))

        if self.has_global_cost():

            rows.append((
                "Global Cost",
                str(self.global_cost)
            ))

        if self.has_max_unit_spawn():

            rows.append((
                "Max Unit Spawn",
                str(self.max_unit_spawn)
            ))

        if self.cool_start:

            rows.append((
                "Units Start on Cooldown",
                "Yes"
            ))

        if self.has_cannon_multiplier():

            rows.append((
                "Cat Cannon",
                f"{self.cannon_multiplier}%"
            ))

        if self.has_unit_speed_override():

            if self.unit_speed_mode == "MULTIPLY":

                value = f" by {self.unit_speed}%"

            else:

                value = f" to {self.unit_speed}"

            rows.append((
                "Unit Speed",
                f"{self.unit_speed_mode.title()}{value}"
            ))

        if self.has_enemy_speed_override():

            if self.enemy_speed_mode == "MULTIPLY":

                value = f" by {self.enemy_speed}%"

            else:

                value = f" to {self.enemy_speed}"

            rows.append((
                "Enemy Speed",
                f"{self.enemy_speed_mode.title()}{value}"
            ))

        for rarity, times, delay in zip(
            RARITY_NAMES,
            self.deploy_duplication_times,
            self.deploy_duplication_delay
        ):

            if times > 0:

                rows.append((
                    f"{rarity} Copy",
                    f"{times} times after "
                    f"{format_seconds(delay)}"
                ))

        for rarity, multiplier in zip(
            RARITY_NAMES,
            self.cooldown_multiplier
        ):

            if multiplier != 100:

                rows.append((
                    f"{rarity} Cooldown",
                    f"{multiplier}%"
                ))
        for rarity, multiplier in zip(
            RARITY_NAMES,
            self.cost_multiplier
        ):

            if multiplier != 100:

                rows.append((
                    f"{rarity} Cost",
                    f"{multiplier}%"
                ))

        return rows