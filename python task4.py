
def get_cats_info(path):
    cats_info = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                cat_id, name, age = line.strip().split(",")

                cat = {
                    "id": cat_id,
                    "name": name,
                    "age": age
                }

                cats_info.append(cat)

    except FileNotFoundError:
        print("Файл не знайдено")
    except (OSError, UnicodeDecodeError):
        print("Помилка читання файлу")
    except ValueError:
        print("Помилка у форматі даних")

    return cats_info


cats_info = get_cats_info("cats_file.txt")
print(cats_info)
