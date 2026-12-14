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
(write this in your own words)
