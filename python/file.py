import os
import shutil

TARGET_DIR = "C:\\Users\\zheme\\Desktop\\杂七杂八"
suffix_map = {".pdf":"pdf", ".jpg":"img", ".mp4":"vedio",".md":"md",".chm":"chm",".url":"url",".xlsx":"xlsx",".txt":"txt",".docx":"word"}

for name in os.listdir(TARGET_DIR):
    full_path = os.path.join(TARGET_DIR, name)
    if os.path.isfile(full_path):
        _, ext = os.path.splitext(name)
        if ext in suffix_map:
            target_folder = os.path.join(TARGET_DIR, suffix_map[ext])
            if not os.path.exists(target_folder):
                os.mkdir(target_folder)
            shutil.move(full_path, target_folder)