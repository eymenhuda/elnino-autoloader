#!/usr/bin/env python3
"""Print the PS5 Payload Manager source (repo.json) for a release ELF.

Format: https://github.com/itsPLK/ps5-payload-manager/blob/main/CUSTOM_REPOSITORIES.md
"""

import argparse
import datetime
import hashlib
import json
import os
import sys


def build_manifest(repo, tag, version, elf):
    with open(elf, "rb") as stream:
        checksum = hashlib.sha256(stream.read()).hexdigest()
    filename = os.path.basename(elf)
    raw = "https://raw.githubusercontent.com/%s/main/" % repo
    return {
        "name": "ElNino eymenhuda's Fork Autoloader",
        "icons_url": raw + ".github/assets/icons.json",
        "payloads": [
            {
                # Installed copies are matched by id: never change it.
                "id": "elnino-autoloader",
                "name": "ElNino eymenhuda's Fork Autoloader",
                "filename": filename,
                "url": "https://github.com/%s/releases/download/%s/%s" % (repo, tag, filename),
                "description": "Offline ElNino WebKit autoloader installer for PS5 firmware 14.00-14.42.",
                "version": "v" + version,
                "last_update": datetime.datetime.now(datetime.timezone.utc).date().isoformat(),
                "category": "Loaders",
                "checksum": checksum,
                "author": "eymenhuda",
                "icon_key": "elnino-autoloader",
                "details_url": raw + "README.md",
                "source": "https://github.com/%s/releases" % repo,
            }
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", required=True, help="GitHub repository, owner/name")
    parser.add_argument("--tag", required=True, help="release tag, e.g. elnino-v1.0.7")
    parser.add_argument("--version", required=True, help="WKAL_VERSION, e.g. 1.0.7")
    parser.add_argument("--elf", required=True, help="release ELF, named as uploaded")
    args = parser.parse_args()
    try:
        manifest = build_manifest(args.repo, args.tag, args.version, args.elf)
    except OSError as error:
        print("Error: cannot read the release ELF: %s" % error, file=sys.stderr)
        return 1
    json.dump(manifest, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
