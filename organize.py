import shutil
from pathlib import Path

CATEGORY_EXTENSIONS = {
    "Images": ["jpg", "jpeg", "png", "gif", "webp"],
    "Documents": ["pdf", "docx", "txt", "md", "xlsx"],
    "Archives": ["zip", "tar", "gz", "rar"],
    "Videos": ["mp4", "mkv", "avi"],
}


def category_for(filename):
    extension = Path(filename).suffix.lower().lstrip(".")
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


def organize_folder(folder, dry_run=False):
    folder = Path(folder)
    summary = {}
    for item in sorted(folder.iterdir()):
        if not item.is_file():
            continue
        if is_hidden(item.name):
            continue
        category = category_for(item.name)
        destination = unique_path(folder / category / item.name)
        if not dry_run:
            destination.parent.mkdir(exist_ok=True)
            shutil.move(str(item), str(destination))
        summary[category] = summary.get(category, 0) + 1
    return summary
