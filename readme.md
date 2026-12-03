# File Organizer

A Python script that sorts the files in a messy folder (like Downloads) into subfolders by file type. It shows a preview first, so nothing moves until you confirm.

## Features
- Sorts files into `Images`, `PDFs`, `Videos`, `Code`, `Documents` and `Others`
- Preview mode: shows where each file will go before moving anything
- Asks for confirmation (y/n) before moving
- Skips existing subfolders and only moves files
- Handles uppercase extensions (`.JPG` and `.jpg` are treated the same)

## Tech Used
- Python
- `os` and `shutil` (built-in libraries)

## How to Run
1. Install Python
2. Clone this repo or download `organizer.py`
3. Run in the terminal:
   ```
   python organizer.py
   ```
4. Enter the full path of the folder you want to organize, for example:
   ```
   C:\Users\YourName\Desktop\test-messy
   ```
5. Check the preview, then type `y` to move the files

## Note
Try it on a test folder first, not on your important files.

## Known Limitations
- If two files with the same name end up in the same category folder, the move may fail
- No undo option yet

## Future Improvements
- Handle duplicate file names
- Add an undo feature
- Let users customize the file categories

## Author
Sharanya
GitHub: https://github.com/sharashara86