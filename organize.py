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
