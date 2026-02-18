from __future__ import annotations

def get_cats_info(path: str) -> list[dict[str, str]]:
    cats: list[dict[str, str]] = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split(",")
                if len(parts) != 3:
                    continue

                cat_id, name, age = parts[0], parts[1], parts[2]

                cats.append({
                    "id": cat_id,
                    "name": name,
                    "age": age
                })

    except (FileNotFoundError, OSError):
        return []

    return cats

cats_info = get_cats_info("cats_file.txt")
print(cats_info)