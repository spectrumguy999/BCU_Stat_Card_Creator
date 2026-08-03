class TraitManager:
    def __init__(self, pack_data):
        """
        Creates a lookup table for every trait.

        The dictionary uses:
            (pack_id, trait_id) -> trait_name
        """

        self.traits = {}

        self.load_vanilla_traits()
        self.load_custom_traits(pack_data)

    def load_vanilla_traits(self):
        """Loads the built-in Battle Cats traits."""

        vanilla_traits = {
            0: "Red",
            1: "Floating",
            2: "Dark",
            3: "Metal",
            4: "Angel",
            5: "Alien",
            6: "Zombie",
            7: "Aku",
            8: "Relic",
            9: "White",
            10: "Eva",
            11: "Witch",
            12: "Baron",
            13: "Beast",
            14: "Sage",
            15: "Villain"
        }

        for trait_id, name in vanilla_traits.items():
            self.traits[("000000", trait_id)] = name

    def load_custom_traits(self, pack_data):
        """Loads every custom trait contained in the pack."""

        for trait in pack_data["traits"]["data"]:
            val = trait["val"]

            pack = val["id"]["pack"]
            trait_id = val["id"]["id"]
            name = val["name"]

            self.traits[(pack, trait_id)] = name

    def get_trait_name(self, trait):
        """
        Returns the readable name of a trait.
        """

        pack = trait["pack"]
        trait_id = trait["id"]

        return self.traits.get(
            (pack, trait_id),
            f"Unknown ({pack}:{trait_id})"
        )