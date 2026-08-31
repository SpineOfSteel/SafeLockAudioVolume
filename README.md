Suppress annoying (and dangerous) system defaulting 100% volume by Windows Sounds, FXSound, etc.,
<img width="509" height="194" alt="image" src="https://github.com/user-attachments/assets/50d550f5-0be1-4a64-b0e8-f1cd9a9e89b3" />

## requirements

`pip install pycaw comtypes`

download/clone this repo

open cmd and run `python aud.py`

## default

15% volume, change it to whatever you prefer

Tested on Win 10 and 11

## run on startup

Instead of placing a aud.py Python file in the Startup folder, you can create a Batch (.bat) file that runs your script and then pauses.
- Open Notepad (or your favorite text editor).
- Paste the following:
```
@echo off
python "C:\path\to\your\aud.py"
pause
```
 - Be sure to replace C:\path\to\your\aud.py with the actual absolute path to your file).
 - Save the file and change the file extension to .bat (for example: run_my_script.bat).
 - Ensure "Save as type" is set to All Files (.) so it doesn't accidentally save as a .txt file.
 - Press Win + R, type shell:startup, and hit Enter. Move your new .bat file (or a shortcut to it) into this Startup folder.


