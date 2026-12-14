# Downloads Organizer: Specification

## Purpose
A command-line tool that sorts the files in one folder into
category subfolders based on their file extension.

## Categories
- Images: jpg, jpeg, png, gif, webp
- Documents: pdf, docx, txt, md, xlsx
- Archives: zip, tar, gz, rar
- Videos: mp4, mkv, avi
- Other: everything else

## Rules
1. Only process files directly inside the selected folder.
2. Do not enter subfolders.
3. Ignore hidden files (names starting with a dot).
4. Extensions are case-insensitive (PHOTO.JPG counts as jpg).
5. Never overwrite an existing file.
6. If a name already exists in the destination, add a numbered
   suffix: report.pdf becomes report_1.pdf, then report_2.pdf.
7. Support --dry-run: show what would happen, move nothing.
8. Print a summary of how many files went to each category.

## Out of scope
- No GUI, no web framework.
- No recursion into subfolders.
