from __future__ import annotations

def total_salary(path: str) -> tuple[int, float]:
    total = 0
    count = 0

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                try:
                    name, salary_str = line.split(",")
                    salary = int(salary_str)
                except ValueError:
                    continue

                total += salary
                count += 1

    except FileNotFoundError:
        return 0, 0.0
    except OSError:
        return 0, 0.0

    average = total / count if count else 0.0
    return total, average

total, average = total_salary("salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")