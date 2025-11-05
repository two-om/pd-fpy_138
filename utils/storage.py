import os
import json


def save_image(image_bytes: bytes, text: str) -> str:
    filename = text.lower().replace(" ", "_") + ".jpg"
    file_path = os.path.join("data", filename)
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, "wb") as f:
        f.write(image_bytes)
    return file_path


def append_info_to_json(file_path: str, info: dict):
    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump([info], f, ensure_ascii=False, indent=4)
        return

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    data.append(info)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)