import json
import shutil
from pathlib import Path


ROOT = Path(__file__).parent

def find_animation_icon(animation_folder):

    # First: animations inside the pack
    icon = (
        ROOT
        / "animations"
        / animation_folder
        / "icon_display.png"
    )

    if icon.exists():
        return icon

    # Second: shared _local animations
    icon = (
        ROOT.parent
        / "_local"
        / "animations"
        / animation_folder
        / "icon_display.png"
    )

    if icon.exists():
        return icon

    return None


def extract_vanilla():

    output = ROOT / "icons" / "000000"
    output.mkdir(parents=True, exist_ok=True)

    copied = 0

    for folder in sorted(ROOT.iterdir()):

        if not folder.is_dir():
            continue

        if not (
            folder.name.isdigit()
            and len(folder.name) == 3
        ):
            continue

        source = folder / f"edi_{folder.name}.png"

        if not source.exists():
            continue

        shutil.copy2(
            source,
            output / f"{folder.name}.png"
        )

        copied += 1

    print(f"Copied {copied} vanilla enemy icons.")


def extract_custom():

    with open(ROOT / "pack.json", "r", encoding="utf-8") as f:
        pack = json.load(f)

    pack_id = pack["desc"]["id"]

    output = ROOT / "icons" / pack_id
    output.mkdir(parents=True, exist_ok=True)

    copied = 0

    for enemy in pack["enemies"]["data"]:

        enemy = enemy["val"]

        enemy_id = enemy["id"]["id"]

        animation_folder = enemy["anim"]["id"]

        icon = find_animation_icon(
            animation_folder
        )

        if icon is None:

            print(
                f"Missing icon for enemy {enemy_id}: "
                f"{animation_folder}"
            )
            continue

        shutil.copy2(
            icon,
            output / f"{enemy_id:03}.png"
        )

        copied += 1

    print(f"Copied {copied} custom enemy icons.")
    print(f"Output: {output}")


def main():

    if (ROOT / "pack.json").exists():

        print("Custom pack detected.\n")
        extract_custom()

    else:

        print("Vanilla assets detected.\n")
        extract_vanilla()


if __name__ == "__main__":
    main()

