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

## Part 10: Custom configuration (--config)

- Given types.json containing {"psd": "Design"} and a file logo.psd,
  running with --config types.json moves it to Design/.
- Given types.json containing {"jpg": "Photos"}, photo.jpg goes to
  Photos/ (a custom mapping overrides a built-in one).
- Given a custom mapping for psd only, report.pdf still goes to
  Documents/ (built-in mappings still apply).
- Given --config pointing to a file that does not exist, the program
  prints a clear error, exits with code 2, and moves nothing.
- Given --config pointing to a file that is not valid JSON, the program
  prints an error naming the file, exits with code 2, and moves nothing.
- Given --config whose JSON is not an object of text values, the program
  exits with code 2 and moves nothing.
- Without --config, behaviour is unchanged.
- Config keys are case-insensitive and may start with a dot
  (".PSD" means the same as "psd").

## Acceptance tests

- Given a folder with one .jpg, after running, the file is in Images/.
- Given a file named .secret, after running, the file is still in place.
- Given a.txt in the folder and Documents/a.txt already existing, the new
  file becomes a_1.txt and the old one is untouched.
- Given --dry-run, no file moves, and the summary still prints.
- Given an empty folder, the program prints a summary of zero files and
  does not crash.
END
- Given a folder containing `photo.JPG` and `photo.jpg`, after running, `Images` holds both files, neither renamed.
- Given the folder after one run, containing only the `Images` folder, after running again, the program printed `Organized 0 file(s):` and moved nothing.
