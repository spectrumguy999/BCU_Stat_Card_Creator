import json
from pathlib import Path
from ability_manager import AbilityManager
from enemy import Enemy
from trait_manager import TraitManager
from stage_enemy_name_database import EnemyNameDatabase
from stage_enemy_name_database import enemy_database

class Pack:

    def __init__(self, filename):
        self.filename = Path(filename)
        self.data = None
        self.enemies = []
        self.pack_id = None

    def load(self):

        with self.filename.open("r", encoding="utf-8") as f:
            self.data = json.load(f)
            # Create the trait manager.
            # It only needs to be created once per pack.
            self.trait_manager = TraitManager(self.data)
            self.ability_manager = AbilityManager()

        for enemy_data in self.data["enemies"]["data"]:
            self.enemies.append(
            Enemy(
            enemy_data,
            self.trait_manager,
            self.ability_manager
        )
            )
        with self.filename.open("r", encoding="utf-8") as f:
            self.data = json.load(f)

        self.pack_id = self.data["desc"]["id"]

        print(f"Loaded {len(self.enemies)} enemies.")

        enemy_database.save_pack(self)