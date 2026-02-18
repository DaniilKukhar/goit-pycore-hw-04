from __future__ import annotations
import sys
from pathlib import Path
from colorama import Fore, Style, init

def print_tree(root: Path, prefix: str = "") -> None:
    items = sorted(root.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))

    for index, item in enumerate(items):
        is_last = index == len(items) - 1
        branch = "└── " if is_last else "├── "
        next_prefix = prefix + ("    " if is_last else "│   ")

        if item.is_dir():
            print(prefix + branch + Fore.CYAN + item.name + Style.RESET_ALL)
            print_tree(item, next_prefix)
        else:
            print(prefix + branch + Fore.GREEN + item.name + Style.RESET_ALL)

def main() -> None:
    init(autoreset=True)

    if len(sys.argv) != 2:
        print(Fore.RED + "Помилка: вкажіть шлях до директорії.")
        print(Style.DIM + "Приклад: python hw03.py /шлях/до/директорії" + Style.RESET_ALL)
        sys.exit(1)

    path = Path(sys.argv[1])

    if not path.exists():
        print(Fore.RED + f"Помилка: шлях не існує -> {path}")
        sys.exit(1)

    if not path.is_dir():
        print(Fore.RED + f"Помилка: шлях не веде до директорії -> {path}")
        sys.exit(1)

    print(Fore.CYAN + f"{path.name}/" + Style.RESET_ALL)
    print_tree(path)

if __name__ == "__main__":
    main()