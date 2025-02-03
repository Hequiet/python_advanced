"""
Здесь происходит логика обработки изображения
"""
import os.path
from typing import Optional

from PIL import Image, ImageFilter

SAVE_FILE_PATH = './blur_img'
os.makedirs(SAVE_FILE_PATH, exist_ok=True)

def blur_image(src_filename: str, dst_filename: Optional[str] = None):
    """
    Функция принимает на вход имя входного и выходного файлов.
    Применяет размытие по Гауссу со значением 5.
    """
    if not dst_filename:
        dst_filename = f'blur_{os.path.basename(src_filename)}'

    with Image.open(src_filename) as img:
        img.load()
        new_img = img.filter(ImageFilter.GaussianBlur(5))
        blur_path = os.path.join(SAVE_FILE_PATH, dst_filename)
        new_img.save(blur_path)
    return blur_path