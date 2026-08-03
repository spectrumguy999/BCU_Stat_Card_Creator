class Attack:

    def __init__(self, attack_data):

        self.name = attack_data.get("str", "")

        self.damage = attack_data["atk"]

        self.ld0 = attack_data["ld0"]
        self.ld1 = attack_data["ld1"]

        self.area = attack_data["range"]

        self.proc = attack_data["proc"]