import requests
import os


def upload_to_yadisk(local_path: str, token: str) -> dict:
    file_name = os.path.basename(local_path)
    yadisk_folder = "cats"
    yadisk_path = f"/{yadisk_folder}/{file_name}"

    headers = {"Authorization": f"OAuth {token}"}

    folder_url = "https://cloud-api.yandex.net/v1/disk/resources"
    requests.put(folder_url, headers=headers, params={"path": yadisk_folder})

    upload_url = "https://cloud-api.yandex.net/v1/disk/resources/upload"
    params = {"path": yadisk_path, "overwrite": "true"}

    upload_link_response = requests.get(upload_url, headers=headers, params=params)
    if upload_link_response.status_code != 200:
        print("Ошибка при получении upload URL:", upload_link_response.status_code)
        return {"status": "error", "path": yadisk_path}

    upload_link = upload_link_response.json().get("href")
    with open(local_path, "rb") as f:
        upload_response = requests.put(upload_link, files={"file": f})

    if upload_response.status_code == 201:
        print("Файл успешно загружен на Яндекс.Диск!")
        return {"status": "success", "path": yadisk_path}
    else:
        print("Ошибка при загрузке файла:", upload_response.status_code)
        return {"status": "error", "path": yadisk_path}