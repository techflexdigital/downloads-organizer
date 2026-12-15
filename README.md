# Downloads Organizer

A command-line tool that sorts the files in one folder into category
subfolders (Images, Documents, Archives, Videos, Other) by file extension.
It uses only the Python standard library.

## Usage

    python3 organize.py FOLDER
    python3 organize.py FOLDER --dry-run

`--dry-run` shows what would happen without moving any files.

## Rules

- Only files directly inside the folder are processed (no subfolders).
- Hidden files (names starting with a dot) are ignored.
- Extensions are case-insensitive.
- Existing files are never overwritten: duplicates become name_1.ext,
  name_2.ext, and so on.

## Run the tests

    python3 -m unittest -v

See SPEC.md for the full specification and NOTES.md for project notes.

## Example output

A real run of the tests and the program is saved in
[docs/demo-output.txt](docs/demo-output.txt).

## Custom categories (--config)

Add your own file types with a JSON file that maps extensions to category
names:

    {"psd": "Design", "py": "Code"}

Run it with:

    python3 organize.py FOLDER --config types.json

A custom mapping overrides a built-in one. If the config file is missing or
invalid, the program stops with an error and moves nothing.
