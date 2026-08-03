from attack import Attack
class Enemy:
    

    def __init__(self, enemy_data, trait_manager, ability_manager):
        self.index = enemy_data["ind"]

        val = enemy_data["val"]
        de = val["de"]

        IGNORED_ATTACK_NAMES = {
        "revenge",
        "resurrection",
        "counterattack",
        "burrow",
        "resurface",
        "revive",
        "sacrifice",
    }

        # --------------------
        # Basic information
        # --------------------
        self.name = self.extract_text(val["names"])
        self.description = self.extract_text(val["description"])

        # --------------------
        # Stats
        # --------------------
        self.hp = de["hp"]
        self.speed = de["speed"]
        self.range = de["range"]
        self.kb = de["hb"]
        self.tba = de["tba"]
        self.drop = round(de["drop"] * 3.95, 2)
        "We can't actually fetch the following data since "
        "this shi aint stored in the pack.json so its left blank here"
        self.attack_frequency = None
        self.dps = None
        self.attacks = []

        for attack_data in de["atks"]["pool"]:

            attack = Attack(attack_data)

            if attack.name.lower() in IGNORED_ATTACK_NAMES:
                continue

            if attack.damage <= 0:
                continue

            self.attacks.append(attack)

        self.attack_damages = [
            attack.damage
            for attack in self.attacks
        ]

        self.damage = sum(self.attack_damages)
        self.common_proc = de["common"]
        self.has_area_attack = any(
            attack.area
            for attack in self.attacks
        )

        self.has_single_attack = any(
            not attack.area
            for attack in self.attacks
        )
        
        # Raw BCU data (used by managers)
        self.rep = de["rep"]
        self.abi = de["abi"]

        # Convert raw trait data into readable names.
        self.traits = [
            trait_manager.get_trait_name(trait)
            for trait in de["traits"]
        ]

        # Parse abilities.
        self.abilities = ability_manager.parse_enemy(self)
        
    #Helpers

    def extract_text(self, text_dict):
        """
        Extracts the first available localized string.
        """

        if not text_dict["dat"]:
            return ""

        return text_dict["dat"][0]["val"]

    def formatted_range(self):

        damaging = [
            attack
            for attack in self.attacks
            if attack.damage > 0
        ]

        if not damaging:
            return str(self.range)

        ld0 = min(a.ld0 for a in damaging)
        ld1 = max(a.ld1 for a in damaging)

        if ld0 == 0 and ld1 == 0:
            return str(self.range)

        return f"{self.range} ({ld0}~{ld1})"
        
    def formatted_description(self):

        description = self.description.replace("<br>", "\n")
        traits = ", ".join(self.traits)

        return (
            f"{self.name} ({traits})\n"
            f"{description.strip()}"
        )
    
    def set_attack_frequency(self, frames):

        self.attack_frequency = frames

        if frames and frames > 0:
            self.dps = self.damage / (frames / 30)
        else:
            self.dps = None
             
    def print_summary(self):
        print(f"Enemy #{self.index}")
        print(f"Name: {self.name}")
        print(f"HP: {self.hp}")
        print(f"Speed: {self.speed}")
        print(f"KB: {self.kb}")
        print(f"TBA: {self.tba}")
        print(f"Drop: {self.drop} * 3.95")
        print(f"Traits: {self.traits}")
        area, single = self.attack_types()
        if self.attack_frequency is not None:
            seconds = self.attack_frequency / 30

            if seconds.is_integer():
                seconds_text = f"{int(seconds)}s"
            else:
                seconds_text = f"{seconds:.2f}s"

            print(f"Attack Frequency: {self.attack_frequency}f ({seconds_text})")
            print(f"DPS: {self.dps:.0f}")
        print(f"Total Damage: {self.damage}")
        print(f"Max Hit: {max(self.attack_damages) if self.attack_damages else 0}")
        print("Description:")
        print(self.formatted_description())

        types = []

        if area:
            types.append("Area")

        if single:
            types.append("Single")

        print(f"Attack Type: {' / '.join(types)}")

        print(f"Damage: {self.damage_string}")

        print(f"Range: {self.formatted_range()}")

    def damage_string(self):

        damages = [
            str(a.damage)
            for a in self.attacks
            if a.damage > 0
        ]

        return " / ".join(damages)
    
    def attack_types(self):

        has_area = any(
            a.area
            for a in self.attacks
            if a.damage > 0
        )

        has_single = any(
            not a.area
            for a in self.attacks
            if a.damage > 0
        )

        return has_area, has_single
    
    @property
    def damage_string(self):
        return " / ".join(map(str, self.attack_damages))
    
    @property
    def dps_string(self):
        return "-" if self.dps is None else f"{self.dps:.0f}"
    
    @property
    def attack_frequency_string(self):

        if self.attack_frequency is None:
            return "-"

        return (
            f"{self.attack_frequency}f "
            f"({self.attack_frequency/30:.2f}s)"
        )
    @property
    def attack_type_string(self):

        if self.has_area_attack and self.has_single_attack:
            return "Area + Single"

        if self.has_area_attack:
            return "Area"

        return "Single"
    
    @property
    def short_damage_string(self):

        text = self.damage_string

        if len(text) <= 44:
            return text

        return text[:41] + "..."
