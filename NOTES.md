# Project Notes

## Architecture
Physical laptop (Linux Mint)
  -> VirtualBox (hypervisor, kernel modules vboxdrv etc.)
    -> VM: Ubuntu Server 24.04.5 LTS (4 GB RAM, 2 CPUs, 30 GB disk)
      -> Python 3.12, Git, OpenSSH server
        -> Downloads Organizer (organize.py, unittest tests)

## Access
- SSH from Mint: ssh -p 2222 zohaib@127.0.0.1
- VirtualBox NAT forwards host port 2222 to guest port 22.

## Decisions
- Command-line app only, Python standard library only
  (pathlib, shutil, argparse, unittest). No frameworks.
- Duplicate files get a _1, _2 suffix. Files with no extension go to Other.
- Branch name is main.

## Problems solved
- VirtualBox 7.0.16 from the Mint repo failed to build its kernel module
  on kernel 7.0 (KVM symbol import error at the modpost stage).
  Fixed by installing VirtualBox 7.2 from Oracle's apt repository.

## What I learned
VirtualBox is virtualization software, and Ubuntu Server is an operating system. Ubuntu Server usually runs on top of VirtualBox, as a guest inside a virtual machine.

    VirtualBox: This is a cross-platform virtualization application. It lets one computer run several operating systems at once, each inside its own virtual machine. It is a "hosted" (type 2) hypervisor, so it needs an existing OS such as Windows, macOS or Linux underneath it.

    Ubuntu Server: This is a Linux-based OS built for servers, with a focus on security, reliability and scalability.

unique_path is called on the destination because that's where an overwrite could happen.

The source path already points to the file being moved, so it always exists. Checking it would tell you nothing about whether the move is safe.

The destination might already hold a file with the same name. A plain move would silently replace that file and lose its data. unique_path(dest) checks whether that path is taken. If it is, the function returns a free variant, usually by adding a suffix like file (1).txt. The move then goes to a name that can't collide with anything.

A failing test ("red") gives you evidence. "I think it works" gives you only a belief.

    The test can detect failure. A red result shows the test is capable of failing, so a later green means something. A test that has never failed might pass no matter what the code does.

    You know what is missing. The failure names a specific behavior that is absent or wrong. It turns a vague feeling into a concrete, reproducible target.

    You can tell when you're done. Once the test goes green, you know your change caused it, because you saw the test go from red to green.

    It doesn't depend on your memory or confidence. Anyone can rerun it and get the same answer, which isn't true of your impression that the code works.
    
## Part 2: Understanding the problem

1. An extension is the part of a filename after the last dot. It tells the computer and the tool what kind of file it is. For example, in holiday.jpg the extension is jpg.
2. A hidden file is one whose name starts with a dot, like .bashrc. If the tool moved them, it could break settings or programs that expect those files in a fixed place.
3. The new file should get a numbered suffix, for example report.pdf becomes report_1.pdf. Overwriting is bad because the original file would be lost for good.
4. When you move a file, it leaves the old place and exists only in the new one. When you copy it, the original stays where it was and a second copy is created.
5. --dry-run protects me from moving files wrongly, because it only reports what would happen and changes nothing. I would use it when I run the tool on a folder for the first time, or when I want to check the plan before the real run.
6. I use a practice folder because if my code has a bug, only throwaway files get messed up and my real files in ~/Downloads stay safe.

## Part 10: Questions before coding --config
- Missing file: --config is optional, but if the user passes a path and the
  file is missing, that is probably a typo, so the program fails with a clear
  message and moves nothing.
- Invalid JSON: fail loudly and name the file (and the line if possible).
  Silently ignoring it would make the user think their mappings applied.
  Stop before any file moves.
- Custom overriding built-in: yes. The user's explicit choice is more specific
  than a default; otherwise a custom jpg -> Photos would be pointless.

## Part 7: Breaking it on purpose
1. README (no extension): I made a file called README with no extension.
   It went to Other (the fallback folder) because it has no extension, so no mapping matches. I think this is correct because an unknown file type shouldn't be guessed at, and a catch-all folder keeps it from being lost or left behind.
2. Folder that does not exist: The program printed "not a folder: <path>" and exited with code 2, with no traceback. Before my fix, calling organize_folder directly crashed with FileNotFoundError. I fixed it by checking is_dir() at the start and raising a ValueError if the path isn't a folder, and added a test.
3. Running twice: The second time, the program did nothing (moved no files) because the category folders are directories, not files, and the tool skips them.
4. photo.JPG and photo.jpg together: Both ended up in Images because Linux treats names with different capital letters as different files. On Windows or macOS this would be different because the file system ignores capitalization, so the two names would collide, and unique_path would give the second file a free name instead of overwriting the first.
5. archive.tar.gz: It went to Archives because the tool only looks at the last extension (.gz) part of the name.

Fixes: only case 2 was a real bug, and I fixed it with a new test. The
other four already worked, and the tests now prove it.
## Part 8: Log of help from Claude

Date | What I was stuck on | What I learned | How I know it works now
--- | --- | --- | ---
14 Dec | VirtualBox failed to install with a DKMS error | The compile worked but the old VirtualBox 7.0.16 could not link against a newer kernel; a newer VirtualBox from Oracle's repo fixed it | The VirtualBox modules showed as loaded and VBoxManage printed version 7.2.22
14 Dec | IndentationError in organize.py | Python needs a real indented statement after a def line, and a comment does not count | python3 -m unittest passed all tests
15 Dec | git push was rejected | GitHub had a commit I made in the browser, so I rebased my commits on top of it | git log showed one straight line and the push was accepted
15 Dec | The terminal got stuck in a pager | Git shows long output in less, and q exits it | The normal prompt came back
