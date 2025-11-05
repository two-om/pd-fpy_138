import os
from utils.cataas import get_cat_image
from utils.storage import save_image, append_info_to_json
from utils.yadisk_upload import upload_to_yadisk


def main():
    text = input("Введите текст для картинки: ")
    token = input("Введите токен Яндекс.Диска: ")

    image_bytes = get_cat_image(text)
    local_path = save_image(image_bytes, text)
    file_size = os.path.getsize(local_path)
    upload_result = upload_to_yadisk(local_path, token)

    info = {
        "file_name": local_path,
        "file_size": file_size,
        "status": upload_result["status"],
        "path": upload_result["path"]
    }

    append_info_to_json("data/result.json", info)
    print("Картинка успешно загружена на Яндекс.Диск!")


if __name__ == "__main__":
    main()