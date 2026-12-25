
import shutil
from pathlib import Path

CATEGORIES = {
    "texts": [".txt", ".md"],
    "images": [".jpg", ".jpeg", ".png"],
    "docs": [".pdf", ".docx"],
    "music": [".mp3", ".wav"],
}


def get_category(file):
    suffix = file.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if suffix in extensions:
            return category
    return "other"

def scan(folder):
    if not folder.is_dir():
        raise ValueError(f"Папка не найдена:{folder}")
    return [item for item in folder.iterdir() if item.is_file()]

def copy_files(files, result):
    for file in files:
        folder = result / get_category(file)
        folder.mkdir(parents=True, exist_ok=True)
        shutil.copy2(file, folder / file.name)

def pack(folder):
    files = scan(folder)
    result = Path(__file__).resolve().parent / "result"
    if folder.resolve().is_relative_to(result):
        raise ValueError("Нельзя упаковывать саму папку result")

    if result.exists():
        shutil.rmtree(result)
    result.mkdir()

    copy_files(files, result)
    shutil.make_archive(result, "zip", result)

def main():
    folder = Path(input("Путь к папке"))
    try:
        pack(folder)
    except ValueError as error:
        print(error)
        return
    print("Готово: result.zip")


if __name__ == "__main__":
    main()
