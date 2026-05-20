import os
import re

_drive = None


def get_drive():
    global _drive
    if _drive is not None:
        return _drive
    from pydrive.auth import GoogleAuth
    from pydrive.drive import GoogleDrive

    gauth = GoogleAuth()
    gauth.LocalWebserverAuth()
    _drive = GoogleDrive(gauth)
    return _drive


def download_images_from_drive(working_dir):
    drive = get_drive()
    file_list = drive.ListFile({"q": "'root' in parents"}).GetList()
    for file1 in file_list:
        if re.search(r"\.jpg", file1["title"], re.IGNORECASE):
            out = re.split(r"\.jp", file1["title"], flags=re.IGNORECASE)[0] + "_new.jpg"
            drive.CreateFile({"id": file1["id"]}).GetContentFile(
                os.path.join(working_dir, out)
            )
        elif re.search(r"\.png", file1["title"], re.IGNORECASE):
            out = re.split(r"\.pn", file1["title"], flags=re.IGNORECASE)[0] + "_new.png"
            drive.CreateFile({"id": file1["id"]}).GetContentFile(
                os.path.join(working_dir, out)
            )
