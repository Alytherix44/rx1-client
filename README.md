# Rx1 Client

Rx1 Client is a visually and brand-redesigned Minecraft Fabric mod based on **Wurst Client v7.57-MC26.3**.

> **Important:** This project is a modified copy/fork of the [Wurst Client](https://github.com/Wurst-Imperium/Wurst7) source code. It is not officially affiliated with, supported, or endorsed by Wurst-Imperium.

## Version

| Information | Value |
| --- | --- |
| Rx1 Client | 7.57 |
| Minecraft | 26.3 |
| Mod loader | Fabric |
| Java | 25 |
| License | GPL-3.0 |

## Features

- Renamed the `net.wurstclient` packages to `net.rx1client`.
- Changed the mod ID to `rx1`, and the mod name and description to `Rx1 Client`.
- Updated the interface color palette, icons, logo, and taco artwork.
- Replaced old `wurstclient.net` links with `rx1client.net`; analytics and updater features continue silently if their endpoints are unreachable.
- The original Wurst Client file was not modified; all transformations were produced in a separate working copy.

## Installation

1. Install Fabric Loader for Minecraft 26.3.
2. Use Java 25.
3. Copy [`Rx1-Client-v7.57-MC26.3.jar`](Rx1-Client-v7.57-MC26.3.jar) into the `mods/` folder.
4. Launch the game using the Fabric profile.

## Verification

SHA-256 digest of the published JAR:

```text
48889b43a7d70faa93757bad8efe6258f232d57a63a8daf970187b3f2bea7e60
```

To check it:

```bash
sha256sum Rx1-Client-v7.57-MC26.3.jar
```

A rebuild in a clean environment produced the same digest.

## Rebuilding

The scripts under `tools/` operate in `build/` without modifying the original Wurst JAR:

```bash
python3 tools/rebrand.py /path/to/Wurst-Client-v7.57-MC26.3.jar
python3 tools/redesign.py
python3 tools/newart.py
python3 tools/package.py
```

`newart.py` uses the `/usr/share/fonts/noto/NotoSans-Bold.ttf` font. JAR entries are packaged with fixed timestamps and compression settings, so the same inputs produce the same SHA-256 digest.

## License and Attribution

The original Wurst Client code is licensed under GPL-3.0 and is **Copyright (c) 2014-2026 Wurst-Imperium and contributors**. This fork is distributed under the same license terms.

- Original project: <https://github.com/Wurst-Imperium/Wurst7>
- License text: [`LICENSE`](LICENSE)
- The original license file is preserved in the JAR as `LICENSE-Wurst-Client.txt`.

This project is not an official Wurst Client distribution. Use is at the user’s own risk and responsibility. JAR integrity and reproducibility were verified before distribution; no in-game runtime testing was performed.
