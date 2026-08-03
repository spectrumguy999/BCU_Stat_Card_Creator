from stage_enemy_name_database import enemy_database
class StageEnemy:

    def __init__(self, data):

        self.enemy = data["enemy"]

        if self.enemy is None:
            raise ValueError("StageEnemy received empty enemy data.")

        self.pack = self.enemy["pack"]
        self.enemy_id = self.enemy["id"]

        self.count = data["number"]

        self.is_boss = data["boss"] > 0

        self.hp_mag = data["multiple"]
        self.atk_mag = data["mult_atk"]

        self.group = data["group"]

        self.spawn_min = data["spawn_0"]
        self.spawn_max = data["spawn_1"]

        self.respawn_min = data["respawn_0"]
        self.respawn_max = data["respawn_1"]

        self.castle_min = data["castle_0"]
        self.castle_max = data["castle_1"]

        self.kill_count = data["kill_count"]

        self.score = data["score"]

        from stage_enemy_name_database import EnemyNameDatabase

        database = EnemyNameDatabase()

        self.name = database.get_name(
            self.pack,
            self.enemy_id
)

    def castle_hp_text(self):

        # BCU's default castle setting is stored as 100 / 0
        if self.castle_min == 100 and self.castle_max == 0:
            return "100%"

        if self.castle_min == 0 and self.castle_max == 0:
            return "—"

        if self.castle_min == self.castle_max:
            return f"{self.castle_min}%"

        return f"{self.castle_min}–{self.castle_max}%"

    def spawn_text(self):

        if self.spawn_max == self.spawn_min:
            return str(self.spawn_max)

        return f"{self.spawn_min}–{self.spawn_max}"

    def respawn_text(self):

        if self.count == 1:
            return "—"

        if self.respawn_max == self.respawn_min:
            return str(self.respawn_max)

        return f"{self.respawn_min}–{self.respawn_max}"

    def group_text(self):

        if self.group_limit is None:
            return ""

        return f"{self.group:03} - {self.group_limit}"

    def amount_text(self):
        if self.count == 0:
            return "Infinite"
        
        return str(self.count)

    def magnification_text(self):

        if self.hp_mag == self.atk_mag:
            return f"{self.hp_mag}%"

        return f"{self.hp_mag}% / {self.atk_mag}%"