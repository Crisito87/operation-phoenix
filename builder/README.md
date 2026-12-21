# Operation Phoenix 1.0: building the English disc image

[English installation](../INSTALL.md) | [Instalação em português](../pt-BR/INSTALL.md)

This folder turns **your own** Japanese disc image of *Bakusou Dekotora Densetsu: Otoko Ippiki Yume Kaidou* (SLPS-01441) into the complete English 1.0 image in one step:

1. it checks that your Track 1 is the known Redump dump,
2. applies the core English patch (text, menus, graphics), and
3. adds English captions to the opening film and English role labels to the ending credits.

The films are decoded from **your** disc on **your** computer. This folder contains no game footage, audio, music or other game data: only our patch, our caption images, timings and scripts. Voices, music and the sung ending theme stay original.

**Tested on Linux only.** The Windows and macOS launchers are included but have not been tested on those systems. The builder verifies its own output: `VERIFIED` means your image is identical to ours.

## What you need
| | Version | Where |
|---|---|---|
| Your disc image | Redump dump, 3 tracks (`.cue` + 3 `.bin`) | your own disc; Track 1 SHA-256 `b5949b69407bace7c7007151847eec2cd8d94a89d0d8813a284ce2e748079c69`, CRC32 `391f40e1` |
| Python | 3.8 or newer, with `numpy` and `pillow` | python.org; then `python3 -m pip install numpy pillow` (Windows: `py -m pip install numpy pillow`) |
| Java | 8 or newer | e.g. Eclipse Temurin (adoptium.net) |
| jPSXdec | **2.1 beta, rev4378 (17 May 2026)** | the author's official release page: github.com/m35/jpsxdec/releases (file `jpsxdec_v2.1-beta.zip`; unzip it and use `jpsxdec.jar`). Tested jar SHA-256 `a7f3202f0982eb953fcd3c7eaa6ce28754ab929237f4e2bba49d163f3491c6a2` |
| Free space | about 2 GB | the output folder |
jPSXdec is not included: it is a separate program by Michael Sabin under a non-commercial licence; please get it from its author.

## Run
* **Windows:** double-click `Build on Windows.bat`.
* **macOS / Linux:** run `build_mac_linux.command` (or `python3 phoenix_build.py`).
* It asks for three things (you can drag files into the window): your Japanese `.cue` file, `jpsxdec.jar`, and a **new** output folder name.

Command-line form: `python3 phoenix_build.py --cue "<Japanese .cue>" --jpsxdec "<jpsxdec.jar>" --out "<new folder>"`

It takes a few minutes (about 3 minutes on the test machine; slower computers take longer). At the end it prints `VERIFIED: identical to the published Operation Phoenix 1.0 build` and the output folder contains a ready-to-play `.cue` + 3 `.bin` files. Open the `.cue` in your emulator.

## Expected checksums of the result
| File | SHA-256 |
|---|---|
| Track 1 | `ec4e0b8726542d822015e6ecba95b2b0914e8d20ec970421d771cf13efc478d1` |
| Track 2 / 3 | unchanged from your disc (`e99372e6727722fc008c66c3fe2de693a8197d9a7ffb7636b30c3270c778c7ad`, `22375bc58b670e393946a575de2e2164047ac78378e718eeedb6bd061543d369`) |

## If something goes wrong
* `Track 1 is not the original Redump dump`: your image is a different dump or already modified. Only the Redump dump is supported.
* `Java was not found` / `Python packages missing`: install the requirement shown.
* `jPSXdec failed`: see `build_log.txt` in the output folder.
* `NOT VERIFIED`: the image was built but differs from the published one (usually another jPSXdec version). It may still play; please report it with a copy of `build_log.txt` after removing personal paths.
* Your input files are only read, never changed. A stopped or failed run never leaves a finished-looking image; delete the output folder and run again.

## Already patched the core yourself?
If you applied the core `.bps` with a patcher (Floating IPS, RomPatcher.js), point the builder at that `.cue`: it recognises the core-patched Track 1 (SHA-256 `7dc16206506f3af4cc27583ad8e33c3fa72b656e44e6979535fac6f1018947f8`) and only adds the films. Without this step the game is fully English except the two films, which stay Japanese.

## Contents
`phoenix_build.py` (the builder), `Bakusou Dekotora - Operation Phoenix (core).bps` (core patch), `overlays/OPENING|ENDING/` (our caption images and `cues_with_overlay.json` timings), launchers, `requirements.txt`.
