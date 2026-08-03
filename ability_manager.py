from ability import (
    Ability,
    CATEGORY_IMMUNITY,
    CATEGORY_PROC,
    CATEGORY_PASSIVE
)
from ability_data import (
    IMMUNITIES,
    PROCS,
    BIT_ABILITIES,
    CANNON_TYPES
)


class AbilityManager:
    """
    Converts raw BCU enemy data into Ability objects.
    """

    # ==========================================================
    # Public
    # ==========================================================

    def parse_enemy(self, enemy):
        """
        Parse every supported ability belonging to an enemy.
        """

        abilities = []

        abilities.extend(
            self._parse_bitflags(enemy.abi)
        )

        abilities.extend(
            self._parse_immunities(enemy.rep)
        )

        abilities.extend(
            self._parse_passives(enemy.rep)
        )

        abilities.extend(
            self._parse_attack_procs(enemy)
        )

        return self._remove_duplicate_abilities(
            abilities
        )

    def _parse_attack_procs(self, enemy):

        abilities = []

        if enemy.common_proc:

            abilities.extend(
                self._parse_attack_proc_dict(
                    enemy.rep["proc"]
                )
            )

        else:

            for attack in enemy.attacks:

                abilities.extend(
                    self._parse_attack_proc_dict(
                        attack.proc
                    )
                )

        return abilities
    
    def _parse_bitflags(self, abi):

        abilities = []

        for bit, info in BIT_ABILITIES.items():

            if abi & bit:

                abilities.append(
                    self.create_ability(
                        "",
                        info["icon"],
                        info["text"],
                        CATEGORY_PASSIVE
                    )
                )

        return abilities
    
    def _parse_passives(self, rep):

        return self._parse_passive_proc_dict(
            rep["proc"]
        )

    # ==========================================================
    # Utility
    # ==========================================================

    def create_ability(
        self,
        code,
        icon,
        text,
        category,
        icon_state="default"
    ):
        """
        Creates a generic Ability object.

        Most abilities simply use the default icon.
        Certain abilities (Armor, Weaken, etc.)
        can choose a different icon state.
        """

        return Ability(
            code,
            icon,
            icon_state,
            text,
            category
        )

    def frames_to_seconds(self, frames):
        """
        Converts Battle Cats frames (30 FPS) into a readable string.
        """

        seconds = frames / 30

        if seconds.is_integer():
            return f"{int(seconds)}s"

        return f"{seconds:.2f}s"

    def make_chance_text(self, chance, action):
        return f"{chance}% chance to {action}"

    def make_duration_text(self, chance, action, frames):
        duration = self.frames_to_seconds(frames)
        return f"{chance}% chance to {action} for {duration}"

    def make_multiplier_text(self, action, mult):
        return f"{action} ({mult}%)"

    def make_chance_multiplier_text(self, chance, action, mult):
        return f"{chance}% chance to {action} ({mult}%)"
    
    def make_damage_text(self, chance, action, mult):
        return f"{chance}% chance to {action} ({mult}% damage)"


    def make_toxic_text(self, chance, mult):
        return f"{chance}% chance to inflict Toxic ({mult}% Max HP)"


    def make_base_attack_text(self, mult):
        return f"Deals {mult}% damage to Enemy Base"


    def make_metal_killer_text(self, mult):
        return f"Reduce Metal enemy current HP by {mult}%"
    
    def make_level_text(self, minimum, maximum):
        """
        Creates:
        Lv.4
        Lv.1~4
        """

        if minimum == maximum:
            return f"Lv.{minimum}"

        return f"Lv.{minimum}~{maximum}"

    def make_distance_text(self, minimum, maximum):
        """
        Creates:
        300
        300~600
        """

        if minimum == maximum:
            return str(minimum)

        return f"{minimum}~{maximum}"
    
    def _remove_duplicate_abilities(self, abilities):

        unique = []

        seen = set()

        for ability in abilities:

            key = (
                ability.code,
                ability.text,
                ability.icon_state
            )

            if key in seen:
                continue

            seen.add(key)
            unique.append(ability)

        return unique

    # ==========================================================
    # Immunities
    # ==========================================================

    def _parse_immunities(self, rep):

        abilities = []

        proc = rep.get("proc", {})

        for code, info in IMMUNITIES.items():

            if code not in proc:
                continue

            data = proc[code]

            mult = data.get("mult", 0)
            block = data.get("block", 0)

            name = info["name"]
            icon = info["icon"]
            icon_key = f"IMU_{icon}"

            # Full blocker overrides resistance.
            if block >= 100:

                abilities.append(
                    self.create_ability(
                        code,
                        icon_key,
                        f"{name} Blocker (100%)",
                        CATEGORY_IMMUNITY,
                        "blocker"
                    )
                )

                continue

            # Partial blocker.
            if block > 0:

                abilities.append(
                    self.create_ability(
                        code,
                        icon_key,
                        f"{name} Blocker ({block}%)",
                        CATEGORY_IMMUNITY,
                        "blocker"
                    )
                )

            # Immune.
            if mult == 100:

                abilities.append(
                    self.create_ability(
                        code,
                        icon_key,
                        f"Immune to {name}",
                        CATEGORY_IMMUNITY,
                        "immune"
                    )
                )

            # Resist.
            elif mult > 0:

                abilities.append(
                    self.create_ability(
                        code,
                        icon_key,
                        f"Resist {name} ({mult}%)",
                        CATEGORY_IMMUNITY,
                        "resist"
                    )
                )

            # Weak.
            elif mult < 0:

                abilities.append(
                    self.create_ability(
                        code,
                        icon_key,
                        f"Weak to {name} ({abs(mult)}%)",
                        CATEGORY_IMMUNITY,
                        "weak"
                    )
                )

        return abilities
    
    # ==========================================================
    # Passives
    # ==========================================================

    def _parse_passive_proc_dict(self, proc):

        abilities = []

        # --------------------------
        # Beserk
        # --------------------------

        strong = proc.get("STRONG")

        if strong:

            mult = strong["mult"]

            if mult >= 0:
                text = (
                    f"Attack increased by {mult}% "
                    f"when health drops below "
                    f"{strong['health']}%"
                )

                state = "positive"

            else:
                text = (
                    f"Attack decreased by {abs(mult)}% "
                    f"when health drops below "
                    f"{strong['health']}%"
                )

                state = "negative"

            info = PROCS["STRONG"]

            abilities.append(
                self.create_ability(
                    "STRONG",
                    info["icon"],
                    text,
                    CATEGORY_PROC,
                    state
                )
            )
        # --------------------------
        # Survive
        # --------------------------

        lethal = proc.get("LETHAL")

        if lethal:

            info = PROCS["LETHAL"]

            abilities.append(
                self.create_ability(
                    "LETHAL",
                    info["icon"],
                    f"{lethal['prob']}% chance to survive a lethal strike",
                    CATEGORY_PROC
                )
            )
        # --------------------------
        # Dodge
        # --------------------------

        dodge = proc.get("IMUATK")

        if dodge:

            text = (
                f"{dodge['prob']}% chance to dodge attacks "
                f"for {self.frames_to_seconds(dodge['time'])}"
            )

            if dodge.get("cd", 0) > 0:
                text += (
                    f" ({self.frames_to_seconds(dodge['cd'])} cooldown)"
                )

            info = PROCS["IMUATK"]

            abilities.append(
                self.create_ability(
                    "IMUATK",
                    info["icon"],
                    text,
                    CATEGORY_PROC
                )
            )
        # --------------------------
        # Barrier
        # --------------------------

        barrier = proc.get("BARRIER")

        if barrier:

            text = f"{barrier['health']} HP Barrier"

            if barrier.get("regentime", 0) > 0:
                text += (
                    f". Regenerates after "
                    f"{self.frames_to_seconds(barrier['regentime'])}"
                )

            if barrier.get("timeout", 0) > 0:
                text += (
                    f". Breaks after "
                    f"{self.frames_to_seconds(barrier['timeout'])}"
                )

            info = PROCS["BARRIER"]

            abilities.append(
                self.create_ability(
                    "BARRIER",
                    info["icon"],
                    text,
                    CATEGORY_PROC
                )
            )
        # --------------------------
        # Aku Shield
        # --------------------------

        shield = proc.get("DEMONSHIELD")

        if shield:

            text = f"{shield['hp']} HP Aku Shield"

            if shield.get("regen", 0) > 0:
                text += (
                    f". Regenerates {shield['regen']}% HP after KB"
                )

            info = PROCS["DEMONSHIELD"]

            abilities.append(
                self.create_ability(
                    "DEMONSHIELD",
                    info["icon"],
                    text,
                    CATEGORY_PROC
                )
            )
        # --------------------------
        # Death Surge
        # --------------------------

        deathsurge = proc.get("DEATHSURGE")

        if deathsurge:

            info = PROCS["DEATHSURGE"]

            level_min = max(1, deathsurge["time"] // 20)
            level_max = max(1, deathsurge["maxtime"] // 20)

            levels = self.make_level_text(
                level_min,
                level_max
            )

            distance = self.make_distance_text(
                deathsurge["dis_0"],
                deathsurge["dis_1"]
            )

            text = (
                f"{deathsurge['prob']}% chance to create "
                f"a {levels} Death Surge at {distance}"
            )

            abilities.append(
                self.create_ability(
                    "DEATHSURGE",
                    info["icon"],
                    text,
                    CATEGORY_PROC
                )
            )
        # --------------------------
        # Speed Up
        # --------------------------

        speedup = proc.get("SPEEDUP")

        if speedup:

            mult = speedup["mult"]

            if mult >= 0:
                text = (
                    f"Speed increased by {mult}% "
                    f"when health drops below "
                    f"{speedup['health']}%"
                )

                state = "positive"

            else:
                text = (
                    f"Speed decreased by {abs(mult)}% "
                    f"when health drops below "
                    f"{speedup['health']}%"
                )

                state = "negative"

            info = PROCS["SPEEDUP"]

            abilities.append(
                self.create_ability(
                    "SPEEDUP",
                    info["icon"],
                    text,
                    CATEGORY_PROC,
                    state
                )
            )
        # --------------------------
        # HP Regeneration
        # --------------------------

        regen = proc.get("HPREGEN")

        if regen:

            text = (
                f"{regen['prob']}% chance to heal "
                f"{regen['amount']} HP every "
                f"{self.frames_to_seconds(regen['interval'])}"
            )

            if regen.get("removeProcs"):
                text += " and cleanse all procs"

            info = PROCS["HPREGEN"]

            abilities.append(
                self.create_ability(
                    "HPREGEN",
                    info["icon"],
                    text,
                    CATEGORY_PROC
                )
            )
        # --------------------------
        # Cannon Immunity
        # --------------------------
        cannon = proc.get("IMUCANNON")

        if cannon:

            types = []

            for bit, name in CANNON_TYPES.items():

                if cannon["type"] & bit:
                    types.append(name)

            if len(types) == len(CANNON_TYPES):
                text = "Immune to every Cat Cannon"
            else:
                text = "Immune to " + ", ".join(types)

            info = PROCS["IMUCANNON"]

            abilities.append(
                self.create_ability(
                    "IMUCANNON",
                    info["icon"],
                    text,
                    CATEGORY_PROC
                )
            )
        # --------------------------
        # Burrow
        # --------------------------
        burrow = proc.get("BURROW")

        if burrow:

            if burrow["count"] == -1:
                count = "infinitely"
            else:
                count = f"{burrow['count']} times"

            text = (
                f"Burrows {count} "
                f"for a distance of {burrow['dis']}"
            )

            info = PROCS["BURROW"]

            abilities.append(
                self.create_ability(
                    "BURROW",
                    info["icon"],
                    text,
                    CATEGORY_PROC
                )
            )
        # --------------------------
        # Revive
        # --------------------------
        revive = proc.get("REVIVE")

        if revive:

            if revive["count"] == -1:
                count = "infinitely"
            else:
                count = f"{revive['count']} times"

            text = (
                f"Revives {count} "
                f"after {self.frames_to_seconds(revive['time'])} "
                f"with {revive['health']}% HP"
            )

            revive_type = revive.get("type", {})

            if revive_type.get("imu_zkill"):
                text += ". Immune to Z-Kill"

            if revive_type.get("revive_others"):
                text += ". Revives other Zombies"

            info = PROCS["REVIVE"]

            abilities.append(
                self.create_ability(
                    "REVIVE",
                    info["icon"],
                    text,
                    CATEGORY_PROC
                )
            )
        # --------------------------
        # Counter Attack
        # --------------------------

        counter = proc.get("COUNTER")

        if counter:

            counter_type = counter.get("type", {})

            if counter_type.get("useOwnDamage"):
                text = (
                    f"{counter['prob']}% chance to Counter "
                    f"using this unit's Attack"
                )
            else:
                text = (
                    f"{counter['prob']}% chance to Counter "
                    f"dealing {counter['damage']}% damage"
                )

            wave_mode = counter_type.get("counterWave", 0)

            if wave_mode == 1:
                text += ". Counters Waves and Surges"

            elif wave_mode == 2:
                text += ". Reflects Waves and Surges"

            if counter_type.get("outRange"):
                text += ". Ignores Range"

            if counter_type.get("areaAttack"):
                text += ". Area Attack"

            info = PROCS["COUNTER"]

            abilities.append(
                self.create_ability(
                    "COUNTER",
                    info["icon"],
                    text,
                    CATEGORY_PROC
                )
            )
        # --------------------------
        # Super Armor
        # --------------------------

        armor = proc.get("DMGCUT")

        if armor:

            text = (
                f"{armor['prob']}% chance to reduce damage "
                f"below {armor['dmg']} by "
                f"{armor['reduction']}%"
            )

            armor_type = armor.get("type", {})

            if armor_type.get("procs"):
                text += ". Ignores Procs"

            info = PROCS["DMGCUT"]

            abilities.append(
                self.create_ability(
                    "DMGCUT",
                    info["icon"],
                    text,
                    CATEGORY_PROC
                )
            )
        # --------------------------
        # Mystic Shield
        # --------------------------

        shield = proc.get("DMGCAP")

        if shield:

            shield_type = shield.get("type", {})

            if shield_type.get("nullify"):
                text = (
                    f"{shield['prob']}% chance to nullify "
                    f"damage above {shield['dmg']}"
                )
            else:
                text = (
                    f"{shield['prob']}% chance to reduce "
                    f"damage above {shield['dmg']} "
                    f"to {shield['dmg']}"
                )

            if shield_type.get("procs"):
                text += ". Ignores Procs"

            info = PROCS["DMGCAP"]

            abilities.append(
                self.create_ability(
                    "DMGCAP",
                    info["icon"],
                    text,
                    CATEGORY_PROC
                )
            )
        return abilities
    # ==========================================================
    # Procs
    # ==========================================================
    def _parse_attack_proc_dict(self, proc):

            abilities = []
            # --------------------------
            # Knockback
            # --------------------------

            kb = proc.get("KB")

            if kb:

                info = PROCS["KB"]

                abilities.append(
                    self.create_ability(
                        "KB",
                        info["icon"],
                        self.make_chance_text(
                            kb["prob"],
                            info["name"]
                        ),
                        CATEGORY_PROC
                    )
                )
            # --------------------------
            # Freeze
            # --------------------------

            freeze = proc.get("STOP")

            if freeze:

                info = PROCS["STOP"]

                abilities.append(
                    self.create_ability(
                        "STOP",
                        info["icon"],
                        self.make_duration_text(
                            freeze["prob"],
                            info["name"],
                            freeze["time"]
                        ),
                        CATEGORY_PROC
                    )
                )

            # --------------------------
            # Slow
            # --------------------------

            slow = proc.get("SLOW")

            if slow:

                info = PROCS["SLOW"]

                abilities.append(
                    self.create_ability(
                        "SLOW",
                        info["icon"],
                        self.make_duration_text(
                            slow["prob"],
                            info["name"],
                            slow["time"]
                        ),
                        CATEGORY_PROC
                    )
                )

            # --------------------------
            # Curse
            # --------------------------

            curse = proc.get("CURSE")

            if curse:

                info = PROCS["CURSE"]

                abilities.append(
                    self.create_ability(
                        "CURSE",
                        info["icon"],
                        self.make_duration_text(
                            curse["prob"],
                            info["name"],
                            curse["time"]
                        ),
                        CATEGORY_PROC
                    )
                )

            # --------------------------
            # Seal
            # --------------------------

            seal = proc.get("SEAL")

            if seal:

                info = PROCS["SEAL"]

                abilities.append(
                    self.create_ability(
                        "SEAL",
                        info["icon"],
                        self.make_duration_text(
                            seal["prob"],
                            info["name"],
                            seal["time"]
                        ),
                        CATEGORY_PROC
                    )
                )

            # --------------------------
            # Time Stop
            # --------------------------

            timestop = proc.get("TIME")

            if timestop:

                info = PROCS["TIME"]

                abilities.append(
                    self.create_ability(
                        "TIME",
                        info["icon"],
                        self.make_duration_text(
                            timestop["prob"],
                            info["name"],
                            timestop["time"]
                        ),
                        CATEGORY_PROC
                    )
                )
            # --------------------------
            # Critical Hit
            # --------------------------

            crit = proc.get("CRIT")

            if crit:

                info = PROCS["CRIT"]

                abilities.append(
                    self.create_ability(
                        "CRIT",
                        info["icon"],
                        self.make_damage_text(
                            crit["prob"],
                            info["name"],
                            crit["mult"]
                        ),
                        CATEGORY_PROC
                    )
                )
            # --------------------------
            # Savage Blow
            # --------------------------
            savage = proc.get("SATK")

            if savage:

                info = PROCS["SATK"]

                abilities.append(
                    self.create_ability(
                        "SATK",
                        info["icon"],
                        self.make_damage_text(
                            savage["prob"],
                            info["name"],
                            savage["mult"]
                        ),
                        CATEGORY_PROC
                    )
                )
            # --------------------------
            # Toxic
            # --------------------------
            toxic = proc.get("POIATK")

            if toxic:

                info = PROCS["POIATK"]

                abilities.append(
                    self.create_ability(
                        "POIATK",
                        info["icon"],
                        self.make_toxic_text(
                            toxic["prob"],
                            toxic["mult"]
                        ),
                        CATEGORY_PROC
                    )
                )
            # --------------------------
            # Barrier Break
            # --------------------------
            barrier = proc.get("BREAK")

            if barrier:

                info = PROCS["BREAK"]

                abilities.append(
                    self.create_ability(
                        "BREAK",
                        info["icon"],
                        self.make_chance_text(
                            barrier["prob"],
                            "Break Barriers"
                        ),
                        CATEGORY_PROC
                    )
                )
            # --------------------------
            # Shield Pierce
            # --------------------------
            shield = proc.get("SHIELDBREAK")

            if shield:

                info = PROCS["SHIELDBREAK"]

                abilities.append(
                    self.create_ability(
                        "SHIELDBREAK",
                        info["icon"],
                        self.make_chance_text(
                            shield["prob"],
                            "Break Aku Shields"
                        ),
                        CATEGORY_PROC
                    )
                )
            # --------------------------
            # Sniper
            # --------------------------
            sniper = proc.get("SNIPER")

            if sniper:

                info = PROCS["SNIPER"]

                abilities.append(
                    self.create_ability(
                        "SNIPER",
                        info["icon"],
                        self.make_chance_text(
                            sniper["prob"],
                            info["name"]
                        ),
                        CATEGORY_PROC
                    )
                )
            # --------------------------
            # Base Destroyer
            # --------------------------

            base = proc.get("ATKBASE")

            if base:

                info = PROCS["ATKBASE"]

                mult = base["mult"]

                if mult >= 100:

                    state = "positive"

                else:

                    state = "negative"

                abilities.append(
                    self.create_ability(
                        "ATKBASE",
                        info["icon"],
                        self.make_base_attack_text(
                            mult
                        ),
                        CATEGORY_PROC,
                        state
                    )
                )
            # --------------------------
            # Metal Killer
            # --------------------------
            metal = proc.get("METALKILL")

            if metal:

                info = PROCS["METALKILL"]

                abilities.append(
                    self.create_ability(
                        "METALKILL",
                        info["icon"],
                        self.make_metal_killer_text(
                            metal["mult"]
                        ),
                        CATEGORY_PROC
                    )
                )
            # --------------------------
            # Wave
            # --------------------------
            wave = proc.get("WAVE")

            if wave:

                info = PROCS["WAVE"]

                level = self.make_level_text(
                    wave["lv"],
                    wave["maxlv"]
                )

                wave_type = "Inverted Wave" if wave.get("inverted", False) else "Wave"

                abilities.append(
                    self.create_ability(
                        "WAVE",
                        info["icon"],
                        f"{wave['prob']}% chance to create a {level} {wave_type}",
                        CATEGORY_PROC
                    )
                )
            # --------------------------
            # Mini Wave
            # --------------------------
            mini = proc.get("MINIWAVE")

            if mini:

                info = PROCS["MINIWAVE"]

                level = self.make_level_text(
                    mini["lv"],
                    mini["maxlv"]
                )

                wave_type = "Inverted Mini-Wave" if mini.get("inverted", False) else "Mini-Wave"

                abilities.append(
                    self.create_ability(
                        "MINIWAVE",
                        info["icon"],
                        f"{mini['prob']}% chance to create a {level} {wave_type} ({mini['multi']}% damage)",
                        CATEGORY_PROC
                    )
                )
            # --------------------------
            # Surge
            # --------------------------
            surge = proc.get("VOLC")

            if surge:

                info = PROCS["VOLC"]

                level = self.make_level_text(
                    surge["time"] // 20,
                    surge["maxtime"] // 20
                )

                abilities.append(
                    self.create_ability(
                        "VOLC",
                        info["icon"],
                        f"{surge['prob']}% chance to create a {level} Surge",
                        CATEGORY_PROC
                    )
                )
            # --------------------------
            # Mini Surge
            # --------------------------
            mini = proc.get("MINIVOLC")

            if mini:

                info = PROCS["MINIVOLC"]

                level = self.make_level_text(
                    mini["time"] // 20,
                    mini["maxtime"] // 20
                )

                abilities.append(
                    self.create_ability(
                        "MINIVOLC",
                        info["icon"],
                        f"{mini['prob']}% chance to create a {level} Mini-Surge ({mini['mult']}% damage)",
                        CATEGORY_PROC
                    )
                )

            # --------------------------
            # Blast
            # --------------------------
            blast = proc.get("BLAST")

            if blast:

                info = PROCS["BLAST"]

                distance = self.make_distance_text(
                    blast["dis_0"],
                    blast["dis_1"]
                )

                abilities.append(
                    self.create_ability(
                        "BLAST",
                        info["icon"],
                        f"{blast['prob']}% chance to create a Blast at {distance}",
                        CATEGORY_PROC
                    )
                )
            # --------------------------
            # Warp
            # --------------------------
            warp = proc.get("WARP")

            if warp:

                info = PROCS["WARP"]

                distance = self.make_distance_text(
                    warp["dis"],
                    warp["dis_1"]
                )

                duration = self.frames_to_seconds(
                    warp["time"]
                )

                abilities.append(
                    self.create_ability(
                        "WARP",
                        info["icon"],
                        f"{warp['prob']}% chance to Warp target to {distance} for {duration}",
                        CATEGORY_PROC
                    )
                )

            # --------------------------
            # Weaken / Strengthen PROC
            # --------------------------

            weak = proc.get("WEAK")

            if weak:

                info = PROCS["WEAK"]

                if weak["mult"] <= 100:

                    text = (
                        f"{weak['prob']}% chance to "
                        f"Weaken target's Attack to "
                        f"{weak['mult']}% "
                        f"for {self.frames_to_seconds(weak['time'])}"
                    )

                    state = "negative"

                else:

                    text = (
                        f"{weak['prob']}% chance to "
                        f"Strengthen target's Attack to "
                        f"{weak['mult']}% "
                        f"for {self.frames_to_seconds(weak['time'])}"
                    )

                    state = "positive"

                abilities.append(
                    self.create_ability(
                        "WEAK",
                        info["icon"],
                        text,
                        CATEGORY_PROC,
                        state
                    )
                )
            # --------------------------
            # Armor
            # --------------------------

            armor = proc.get("ARMOR")

            if armor:

                info = PROCS["ARMOR"]

                duration = self.frames_to_seconds(armor["time"])

                if armor["mult"] >= 0:

                    text = (
                        f"{armor['prob']}% chance to "
                        f"Break target's Armor "
                        f"for {duration} "
                        f"(takes {armor['mult']}% more damage)"
                    )

                    state = "negative"

                else:

                    text = (
                        f"{armor['prob']}% chance to "
                        f"Enchant target's Armor "
                        f"for {duration} "
                        f"(takes {abs(armor['mult'])}% less damage)"
                    )

                    state = "positive"

                abilities.append(
                    self.create_ability(
                        "ARMOR",
                        info["icon"],
                        text,
                        CATEGORY_PROC,
                        state
                    )
                )
            # --------------------------
            # Haste
            # --------------------------

            speed = proc.get("SPEED")

            if speed:

                info = PROCS["SPEED"]

                duration = self.frames_to_seconds(speed["time"])

                state = "default"

                if speed["type"] == 0:

                    if speed["speed"] >= 0:
                        action = "increase"
                        state = "positive"
                    else:
                        action = "decrease"
                        state = "negative"

                    text = (
                        f"{speed['prob']}% chance to "
                        f"{action} target's Speed by "
                        f"{abs(speed['speed'])} "
                        f"for {duration}"
                    )

                elif speed["type"] == 1:

                    if speed["speed"] >= 0:
                        action = "increase"
                        state = "positive"
                    else:
                        action = "decrease"
                        state = "negative"

                    text = (
                        f"{speed['prob']}% chance to "
                        f"{action} target's Speed by "
                        f"{abs(speed['speed'])}% "
                        f"for {duration}"
                    )

                else:

                    text = (
                        f"{speed['prob']}% chance to "
                        f"set target's Speed to "
                        f"{speed['speed']} "
                        f"for {duration}"
                    )

                abilities.append(
                    self.create_ability(
                        "SPEED",
                        info["icon"],
                        text,
                        CATEGORY_PROC,
                        state
                    )
                )
            # --------------------------
            # Haste
            # --------------------------
            leth = proc.get("LETHARGY")

            if leth:

                info = PROCS["LETHARGY"]

                duration = self.frames_to_seconds(leth["time"])

                if leth["type"] == 2:

                    text = (
                        f"Lockstep Hex, "
                        f"{leth['prob']}% chance to "
                        f"set target's TBA to "
                        f"{leth['mult']} "
                        f"for {duration}"
                    )

                    state = "lockstep"

                else:

                    if leth["mult"] >= 0:

                        name = "Lethargy"
                        action = "increase"
                        state = "lethargy"

                    else:

                        name = "Energize"
                        action = "decrease"
                        state = "energize"

                    suffix = "%" if leth["type"] == 1 else ""

                    text = (
                        f"{name}, "
                        f"{leth['prob']}% chance to "
                        f"{action} target's TBA by "
                        f"{abs(leth['mult'])}{suffix} "
                        f"for {duration}"
                    )

                abilities.append(
                    self.create_ability(
                        "LETHARGY",
                        info["icon"],
                        text,
                        CATEGORY_PROC,
                        state
                    )
                )
            # --------------------------
            # Delay
            # --------------------------

            delay = proc.get("DELAY")

            if delay:

                info = PROCS["DELAY"]

                if delay["strength"] >= 0:

                    verb = "Delay"
                    state = "delay"

                else:

                    verb = "Advance"
                    state = "advance"

                value = abs(delay["strength"])

                if delay["type"] == 0:

                    text = (
                        f"{delay['prob']}% chance to "
                        f"{verb} target's Respawn by "
                        f"{value}% of current cooldown"
                    )

                elif delay["type"] == 1:

                    text = (
                        f"{delay['prob']}% chance to "
                        f"{verb} target's Respawn by "
                        f"{self.frames_to_seconds(value)}"
                    )

                else:

                    text = (
                        f"{delay['prob']}% chance to "
                        f"{verb} target's Respawn by "
                        f"{value}% of maximum cooldown"
                    )

                abilities.append(
                    self.create_ability(
                        "DELAY",
                        info["icon"],
                        text,
                        CATEGORY_PROC,
                        state
                    )
                )
            # --------------------------
            # Venom
            # --------------------------

            poison = proc.get("POISON")

            if poison:

                info = PROCS["POISON"]

                duration = self.frames_to_seconds(poison["time"])
                interval = self.frames_to_seconds(poison["itv"])

                damage_type = poison["type"]["damage_type"]

                if damage_type == 0:

                    state = "burn"

                    text = (
                        f"{poison['prob']}% chance to Burn target "
                        f"for {duration}, "
                        f"dealing {poison['damage']} damage "
                        f"every {interval}"
                    )

                elif damage_type == 1:

                    state = "poison"

                    text = (
                        f"{poison['prob']}% chance to Poison target "
                        f"for {duration}, "
                        f"dealing {poison['damage']}% of target's "
                        f"maximum HP every {interval}"
                    )

                elif damage_type == 2:

                    state = "bleed"

                    text = (
                        f"{poison['prob']}% chance to Bleed target "
                        f"for {duration}, "
                        f"dealing {poison['damage']}% of target's "
                        f"current HP every {interval}"
                    )

                else:

                    state = "corrode"

                    text = (
                        f"{poison['prob']}% chance to Corrode target "
                        f"for {duration}, "
                        f"dealing {poison['damage']}% of target's "
                        f"lost HP every {interval}"
                    )

                abilities.append(
                    self.create_ability(
                        "POISON",
                        info["icon"],
                        text,
                        CATEGORY_PROC,
                        state
                    )
                )
            return abilities
    
