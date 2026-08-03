import json
from stage_enemy_name_database import enemy_database
from stage_map import StageMap
class StagePack:

    def __init__(self, filename):
        self.filename = filename
        self.maps = []

    def load(self):

        with open(self.filename, "r", encoding="utf-8") as f:
            raw = json.load(f)
            self.pack_id = raw["desc"]["id"]

        maps = raw["mc"]["maps"]["data"]

        for map_data in maps:
            self.maps.append(
                StageMap(map_data["val"])
            )
