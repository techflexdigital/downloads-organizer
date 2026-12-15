import json
import argparse
import shutil
from pathlib import Path

CATEGORY_EXTENSIONS = {
    "Images": ["jpg", "jpeg", "png", "gif", "webp"],
    "Documents": ["pdf", "docx", "txt", "md", "xlsx"],
    "Archives": ["zip", "tar", "gz", "rar"],
    "Videos": ["mp4", "mkv", "avi"],
}


def category_for(filename, custom=None):
    extension = Path(filename).suffix.lower().lstrip(".")
    if custom and extension in custom:
        return custom[extension]
    for category, extensions in CATEGORY_EXTENSIONS.items():
        if extension in extensions:
            return category
    return "Other"


def is_hidden(filename):
    return filename.startswith(".")


def unique_path(path):
    if not path.exists():
        return path
    counter = 1
    while True:
        candidate = path.with_name(f"{path.stem}_{counter}{path.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def organize_folder(folder, dry_run=False, custom=None):
    folder = Path(folder)
    if not folder.is_dir():
        raise ValueError(f"not a folder: {folder}")
    summary = {}
    for item in sorted(folder.iterdir()):
        if not item.is_file():
            continue
        if is_hidden(item.name):
            continue
        category = category_for(item.name, custom)
        destination = unique_path(folder / category / item.name)
        if dry_run:
            print(f"Would move {item.name} -> {category}/{destination.name}")
        else:
            destination.parent.mkdir(exist_ok=True)
            shutil.move(str(item), str(destination))
        summary[category] = summary.get(category, 0) + 1
    return summary


def load_config(path):
    path = Path(path)
    try:
        raw = path.read_text()
    except OSError as error:
        raise ValueError(f"cannot read config file {path}: {error.strerror}")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"{path.name} is not valid JSON (line {error.lineno}): {error.msg}"
        )
    if not isinstance(data, dict):
        raise ValueError(f"{path.name} must contain a JSON object")
    mapping = {}
    for extension, category in data.items():
        name = category.strip() if isinstance(category, str) else ""
        if not name or name in (".", "..") or Path(name).name != name:
            raise ValueError(
                f"{path.name}: invalid category name for {extension!r}"
            )
        mapping[extension.lower().lstrip(".")] = name
    return mapping


def print_summary(summary, dry_run):
    total = sum(summary.values())
    if total == 0:
        print("No files to organize.")
        return
    action = "Would organize" if dry_run else "Organized"
    print(f"{action} {total} file(s):")
    for category in sorted(summary):
        print(f"  {category}: {summary[category]}")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Sort files in a folder into category subfolders."
    )
    parser.add_argument("folder", help="folder to organize")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="show what would happen without moving any files",
    )
    parser.add_argument(
        "--config",
        metavar="FILE",
        help="JSON file mapping extensions to category names",
    )
    args = parser.parse_args(argv)

    folder = Path(args.folder)
    if not folder.is_dir():
        parser.error(f"not a folder: {folder}")

    custom = None
    if args.config:
        try:
            custom = load_config(args.config)
        except ValueError as error:
            parser.error(str(error))

    summary = organize_folder(folder, dry_run=args.dry_run, custom=custom)
    print_summary(summary, args.dry_run)


if __name__ == "__main__":
    main()
