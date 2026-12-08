""""Домашнее задание №4"""

from abc import ABC, abstractmethod

class File(ABC):

    @abstractmethod
    def open(self):
        pass

    @abstractmethod
    def get_file_info(self):
        pass

class TextFile(File):
    def open(self):
        print('Открываем текстовый файл')

    def get_file_info(self):
        print('Это текстовый файл')

class ImageFile(File):
    def open(self):
        print('Открываем изображение')

    def get_file_info(self):
        print('Это графический файл')

class VideoFile(File):
    def open(self):
        print('Воспрозводим видео')

    def get_file_info(self):
        print('Это видеофайл')

files = [
    TextFile(),
    ImageFile(),
    VideoFile(),
]

for file in files:
    file.open()
    file.get_file_info()

class ArchiveFile(File):
    def open(self):
        print('Открываем архив')

    def get_file_info(self):
        print('Это архивный файл')

archive = ArchiveFile()



