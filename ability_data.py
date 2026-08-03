"""
Ability database.

Only contains mappings from BCU identifiers to readable names.
No parsing logic belongs in this file.
"""
# ------------------------------------------------------------------
# Cannon Types for Cannon Immunity
# ------------------------------------------------------------------
CANNON_TYPES = {
    1: "Cannon Waves",
    2: "Slow Beam",
    4: "Thunderbolt",
    8: "Waterblast",
    16: "Holyblast",
    32: "Breakerblast",
    64: "Curseblast"
}
# ------------------------------------------------------------------
# Regular Immunities
# ------------------------------------------------------------------
IMMUNITIES = {

    "IMUKB": {
        "icon": "knockback",
        "name": "Knockback"
    },

    "IMUSTOP": {
        "icon": "freeze",
        "name": "Freeze"
    },

    "IMUSLOW": {
        "icon": "slow",
        "name": "Slow"
    },

    "IMUWAVE": {
        "icon": "wave",
        "name": "Wave"
    },

    "IMUVOLC": {
        "icon": "surge",
        "name": "Surge"
    },

    "IMUWEAK": {
        "icon": "weaken",
        "name": "Weaken"
    },

    "IMUWARP": {
        "icon": "warp",
        "name": "Warp"
    },

    "IMUCURSE": {
        "icon": "curse",
        "name": "Curse"
    },

    "IMUSEAL": {
        "icon": "seal",
        "name": "Seal"
    },

    "IMUSUMMON": {
        "icon": "summon",
        "name": "Summon"
    },

    "IMUPOI": {
        "icon": "poison",
        "name": "Poison"
    },

    "IMUPOIATK": {
        "icon": "toxic",
        "name": "Toxic"
    },

    "IMUMOVING": {
        "icon": "moving_attack",
        "name": "Moving Attack"
    },

    "IMUARMOR": {
        "icon": "armor_break",
        "name": "Armor Break"
    },

    "IMUSPEED": {
        "icon": "haste",
        "name": "Haste"
    },

    "IMUBLAST": {
        "icon": "blast",
        "name": "Blast"
    },

    "IMULETH": {
        "icon": "lethargy",
        "name": "Lethargy"
    },

    "IMUDELAY": {
        "icon": "delay",
        "name": "Delay"
    },

    "CRITI": {
        "icon": "critical",
        "name": "Critical Hits"
    }

}

# ------------------------------------------------------------------
# Offensive abilities (Procs)
# ------------------------------------------------------------------

PROCS = {

    "KB": {
        "icon": "knockback",
        "name": "Knockback"
    },

    "STOP": {
        "icon": "freeze",
        "name": "Freeze"
    },

    "SLOW": {
        "icon": "slow",
        "name": "Slow"
    },

    "CURSE": {
        "icon": "curse",
        "name": "Curse"
    },

    "SEAL": {
        "icon": "seal",
        "name": "Seal"
    },

    "TIME": {
        "icon": "time_stop",
        "name": "Stop Time"
    },
        "CRIT": {
        "icon": "critical",
        "name": "Critical Hit"
    },

    "SATK": {
        "icon": "savage_blow",
        "name": "Savage Blow"
    },

    "POIATK": {
        "icon": "toxic",
        "name": "Toxic"
    },

    "BREAK": {
        "icon": "barrier_break",
        "name": "Barrier Break"
    },

    "SHIELDBREAK": {
        "icon": "shield_break",
        "name": "Shield Break"
    },

    "SNIPER": {
        "icon": "sniper",
        "name": "Sniper Knockback"
    },

    "ATKBASE": {
        "icon": "base_attack",
        "name": "Base Attack"
    },

    "METALKILL": {
        "icon": "metal_killer",
        "name": "Metal Killer"
    },  
    "WAVE": {
        "icon": "wave",
        "name": "Wave"
    },

    "MINIWAVE": {
        "icon": "mini_wave",
        "name": "Mini-Wave"
    },

    "VOLC": {
        "icon": "surge",
        "name": "Surge"
    },

    "MINIVOLC": {
        "icon": "mini_surge",
        "name": "Mini-Surge"
    },

    "BLAST": {
        "icon": "blast",
        "name": "Blast"
    },

    "WARP": {
        "icon": "warp",
        "name": "Warp"
    },
    
    "WEAK": {
        "icon": "weaken",
        "name": "Weaken"
    },

    "ARMOR": {
        "icon": "armor_break",
        "name": "Armor Break"
    },
    "SPEED": {
        "icon": "speed",
        "name": "Speed"
    },

    "LETHARGY": {
        "icon": "lethargy",
        "name": "Lethargy"
    },

    "DELAY": {
        "icon": "delay",
        "name": "Delay"
    },
    "POISON": {
        "icon": "venom",
        "name": "Venom"
    },
    "STRONG": {
        "icon": "beserk",
        "name": "Beserk"
    },
    "LETHAL": {
        "icon": "survive",
        "name": "Survive"
    },
    "IMUATK": {
        "icon": "dodge",
        "name": "Dodge"
    },
    "BARRIER": {
        "icon": "barrier",
        "name": "Barrier"
    },
    "DEMONSHIELD": {
        "icon": "aku_shield",
        "name": "Aku Shield"
    },
    "DEATHSURGE": {
        "icon": "death_surge",
        "name": "Death Surge"
    },
    "SPEEDUP": {
        "icon": "speed_up",
        "name": "Speed Up"
    },
    "HPREGEN": {
        "icon": "hpregen",
        "name": "HP Regen"
    },
    "IMUCANNON": {
        "icon": "cannon_immunity",
        "name": "Cannon Immunity"
    },

    "BURROW": {
        "icon": "burrow",
        "name": "Burrow"
    },

    "REVIVE": {
        "icon": "revive",
        "name": "Revive"
    },
    "COUNTER": {
        "icon": "counter",
        "name": "Counter"
    },

    "DMGCUT": {
        "icon": "super_armor",
        "name": "Super Armor"
    },

    "DMGCAP": {
        "icon": "mystic_shield",
        "name": "Mystic Shield"
    },
}
# ------------------------------------------------------------------
# Passive bit abilities (stored in enemy.abi)
# ------------------------------------------------------------------

BIT_ABILITIES = {

    1 << 5: {
        "icon": "wave_blocker",
        "text": "Stops Waves"
    },

    1 << 6: {
        "icon": "sniper_immunity",
        "text": "Immune to Sniper"
    },

    1 << 7: {
        "icon": "time_immunity",
        "text": "Immune to Time Stop"
    },

    1 << 8: {
        "icon": "ghost",
        "text": "Cannot be directly targeted"
    },

    1 << 11: {
        "icon": "self_destruct",
        "text": "Leaves the battlefield after attacking"
    },

    1 << 12: {
        "icon": "theme_immunity",
        "text": "Immune to Theme Change"
    },

    1 << 19: {
        "icon": "counter_surge",
        "text": "Reflects Surges"
    }  
}
