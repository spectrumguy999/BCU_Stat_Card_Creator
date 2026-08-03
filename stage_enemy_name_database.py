from pathlib import Path


class EnemyNameDatabase:

    def __init__(self):

        self.folder = Path("data")
        self.folder.mkdir(exist_ok=True)

        self.cache = {}

    # --------------------
    # Save a custom pack
    # --------------------

    def save_pack(self, pack):
        

        path = self.folder / f"{pack.pack_id}.txt"

        with open(path, "w", encoding="utf-8") as f:

            for enemy in sorted(
                pack.enemies,
                key=lambda e: e.index
            ):

                f.write(
                    f"{enemy.index:03}\t{enemy.name}\n"
                )

        self.cache.pop(pack.pack_id, None)


    # --------------------
    # Internal loader
    # --------------------

    def load_pack(self, pack):

        if pack in self.cache:
            return

        names = {}

        path = self.folder / f"{pack}.txt"

        if path.exists():

            with open(path, encoding="utf-8") as f:

                for line in f:

                    line = line.rstrip("\n")

                    if "\t" in line:

                        idx, name = line.split("\t", 1)

                    else:

                        idx = line
                        name = ""

                    names[int(idx)] = name

        self.cache[pack] = names

    # --------------------
    # Lookup
    # --------------------

    def get_name(
        self,
        pack,
        enemy_id
    ):

        self.load_pack(pack)

        name = (
            self.cache
            .get(pack, {})
            .get(enemy_id)
        )

        if name:

            return name

        if pack == "000000":

            return f"{pack}:{enemy_id}"

        return "Unknown"
    
enemy_database = EnemyNameDatabase()