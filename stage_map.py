from stage import Stage
from stage_enemy_name_database import enemy_database
class StageMap:

    def __init__(self, data):

        self.id = data["id"]["id"]

        self.name = self.get_name(data["names"])

        self.chapter_cost = data["price"] + 1

        self.star_magnifications = data.get("stars", [100])

        self.stages = []

        for stage in data["list"]["data"]:
            self.stages.append(
                Stage(stage["val"])
            )

    def get_name(self, names):

        for entry in names["dat"]:
            if entry["key"] == "en":
                return entry["val"]

        return "Unnamed Map"

    def formatted_star_magnifications(self):

        return " | ".join(
            f"{value}%"
            for value in self.star_magnifications
        )