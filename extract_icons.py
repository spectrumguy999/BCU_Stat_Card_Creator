import json
import shutil
from pathlib import Path


# Place this script inside your BCU workspace folder, i.e. the folder
# that contains all your pack folders (each with its own pack.json)
# and the shared "_local" folder.
ROOT = Path(__file__).parent
OUTPUT_ROOT = ROOT / "icons"


def find_animation_icon(pack_folder, animation_folder):

    # First: animations inside the pack
    icon = (
        pack_folder
        / "animations"
        / animation_folder
        / "icon_display.png"
    )

    if icon.exists():
        return icon

    # Second: shared _local animations in the workspace
    icon = (
        ROOT
        / "_local"
        / "animations"
        / animation_folder
        / "icon_display.png"
    )

    if icon.exists():
        return icon

    return None


def extract_vanilla():

    output = OUTPUT_ROOT / "000000"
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


def extract_pack(pack_folder):

    with open(
        pack_folder / "pack.json",
        "r",
        encoding="utf-8"
    ) as f:
        pack = json.load(f)

    pack_id = pack["desc"]["id"]

    output = OUTPUT_ROOT / pack_id
    output.mkdir(parents=True, exist_ok=True)

    copied = 0
    missing = 0

    for enemy in pack["enemies"]["data"]:

        enemy = enemy["val"]

        enemy_id = enemy["id"]["id"]

        animation_folder = enemy["anim"]["id"]

        icon = find_animation_icon(
            pack_folder,
            animation_folder
        )

        if icon is None:

            print(
                f"  Missing icon for enemy {enemy_id}: "
                f"{animation_folder}"
            )
            missing += 1
            continue

        shutil.copy2(
            icon,
            output / f"{enemy_id:03}.png"
        )

        copied += 1

    print(
        f"  Copied {copied} icons"
        f"{f' ({missing} missing)' if missing else ''}"
        f" -> {output}"
    )


def main():

    pack_folders = sorted(
        folder for folder in ROOT.iterdir()
        if folder.is_dir()
        and folder.name != "_local"
        and (folder / "pack.json").exists()
    )

    if pack_folders:

        print(f"Found {len(pack_folders)} pack(s).\n")

        for pack_folder in pack_folders:

            print(f"{pack_folder.name}:")

            try:
                extract_pack(pack_folder)

            except (KeyError, json.JSONDecodeError) as error:
                print(f"  Skipped, could not read pack.json ({error!r})")

        print(f"\nDone. Output: {OUTPUT_ROOT}")
        return

    # Fallback: run inside a vanilla enemy folder
    print("No packs found, trying vanilla assets.\n")
    extract_vanilla()


if __name__ == "__main__":
    main()
