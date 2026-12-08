# Крестики-нолики

Настольная игра на Python (tkinter): против компьютера (3 уровня сложности, на «Сложной» он непобедим) или вдвоём на одном компьютере. Ведётся счёт, первый ход чередуется.

## Установка (Windows)

1. Откройте страницу **Releases** этого репозитория.
2. Скачайте `TicTacToe-Setup.exe` и запустите — игра установится с ярлыком в меню «Пуск» и на рабочем столе.
   Либо скачайте `TicTacToe.exe` — это портативная версия, установка не нужна.

## Запуск из исходников

```bash
python main.py
```

Нужен Python 3.9+ (tkinter входит в стандартную поставку).

## Как собирается exe

Сборка идёт автоматически в GitHub Actions (`.github/workflows/build.yml`): PyInstaller делает `TicTacToe.exe`, Inno Setup — установщик `TicTacToe-Setup.exe`. Чтобы выпустить версию:

```bash
git tag v1.0.0
git push origin v1.0.0
```

Через пару минут файлы появятся в **Releases**.

Локальная сборка на Windows:

```bash
pip install -r requirements.txt
pyinstaller --onefile --windowed --name TicTacToe main.py
```
