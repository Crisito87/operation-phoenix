# Installing Operation Phoenix 1.0

**English** | [Português Brasileiro](pt-BR/INSTALL.md) · [Home](README.md) · [Download English 1.0](https://github.com/Crisito87/operation-phoenix/releases/download/v1.0.0/Operation_Phoenix_English_1.0.zip)

You need your own **Redump-style 3-track image** (`.cue` + 3 `.bin`) of *Bakusō Dekotora Densetsu* (SLPS-01441). Your files are only read, never changed.

Check your Track 1 first (any hash tool: `sha256sum`, `certutil -hashfile "file" SHA256` on Windows, 7-Zip → CRC SHA):
size 560900256 bytes, CRC32 `391f40e1`, SHA-256 `b5949b69407bace7c7007151847eec2cd8d94a89d0d8813a284ce2e748079c69`.
A different dump, revision or format (single `.bin`, `.iso`, `.chd`, `.pbp`) will not work.

Use the Japanese retail disc (Japan, NTSC-J, SLPS-01441). Match the exact pressing by the hashes below. Start from the Japanese files for each language. The launchers and optional core-only method on this page apply to English.

| Original audio | Bytes | SHA-256, unchanged in the output |
|---|---:|---|
| Track 2 | 42846384 | `e99372e6727722fc008c66c3fe2de693a8197d9a7ffb7636b30c3270c778c7ad` |
| Track 3 | 52148544 | `22375bc58b670e393946a575de2e2164047ac78378e718eeedb6bd061543d369` |

## A. Complete build
Result: the full English game **including the two films**, in a new folder, verified against the published checksum.

### What to install (once)
| | Where to get it |
|---|---|
| **Python 3.8+** | python.org (Windows: tick "Add python.exe to PATH"). Then install the two packages: `python3 -m pip install numpy pillow` (Windows: `py -m pip install numpy pillow`) |
| **Java 8+** | e.g. Eclipse Temurin (adoptium.net) |
| **jPSXdec 2.1 beta (rev4378)** | from its author: [jPSXdec releases](https://github.com/m35/jpsxdec/releases) → `jpsxdec_v2.1-beta.zip`, unzip it anywhere. jPSXdec is a separate program by Michael Sabin under its own non-commercial licence; it is not included here. Tested `jpsxdec.jar` SHA-256 `a7f3202f0982eb953fcd3c7eaa6ce28754ab929237f4e2bba49d163f3491c6a2` |
| about 2 GB free disk space | |

### Run
1. Unzip `Operation_Phoenix_English_1.0.zip` and open its `builder` folder.
2. **Windows:** double-click `Build on Windows.bat`. **macOS:** double-click `build_mac_linux.command` (first time: right-click → Open). **Linux:** run `./build_mac_linux.command`, or `python3 phoenix_build.py`.
3. When asked, give: your Japanese `.cue`, the `jpsxdec.jar` you unzipped, and a **new** output folder name (you can drag files into the window).
4. Wait a few minutes. The builder prints `VERIFIED: identical to the published Operation Phoenix 1.0 build`.
5. Open the new `.cue` from the output folder in your emulator.

Command-line form: `python3 phoenix_build.py --cue "<Japanese .cue>" --jpsxdec "<jpsxdec.jar>" --out "<new folder>"`.
Already applied the core patch yourself? Point the builder at that `.cue`; it recognises the core-patched Track 1 and only adds the films.

| Result | SHA-256 |
|---|---|
| Track 1 | `ec4e0b8726542d822015e6ecba95b2b0914e8d20ec970421d771cf13efc478d1` (CRC32 `bbf742a4`) |
| Track 2 / 3 | unchanged copies of yours |

Troubleshooting: see the builder's `README.md` and `build_log.txt` in the output folder. The builder never overwrites anything and a stopped run never leaves a finished-looking image.

### Which systems have been tested?
| System | Status |
|---|---|
| Linux | **Tested.** The release ZIP was unpacked and built on Linux, and the result matched the published checksum |
| Windows | Launcher included, **not yet tested** on Windows |
| macOS | Launcher included, **not yet tested** on macOS |

If you build on Windows or macOS, please tell us how it went. The builder checks its own result: if it prints `VERIFIED`, your image is identical to ours, whatever system you used.

## B. Core patch only (any BPS patcher)
Result: everything in English **except the two films** (they play as in the Japanese game).
1. Input = your `... (Track 1).bin`; patch = `builder/Bakusou Dekotora - Operation Phoenix (core).bps`; output = a **new file name**.
   - **Floating IPS:** *Apply Patch* → the .bps → your Track 1 → new output name. CLI: `flips --apply "<patch>.bps" "<your Track 1>.bin" "<new output>.bin"` (order: patch, source, output).
   - **RomPatcher.js** (runs locally in the browser): ROM = your Track 1, Patch = the .bps, *Apply patch*.
2. Check the result: CRC32 `99cbf33e`, SHA-256 `7dc16206506f3af4cc27583ad8e33c3fa72b656e44e6979535fac6f1018947f8`.
3. Make a new folder with the patched Track 1 and **unchanged copies** of Track 2 and 3. Copy your `.cue`, change **only** the Track 1 `FILE` name. Keep all `TRACK`/`INDEX` lines:
   ```
   TRACK 01 MODE2/2352 / INDEX 01 00:00:00
   TRACK 02 AUDIO      / INDEX 00 00:00:00, INDEX 01 00:03:42
   TRACK 03 AUDIO      / INDEX 00 00:00:00, INDEX 01 00:03:70
   ```

## Notes
- Tested emulators: DuckStation and RetroArch + PCSX-ReARMed. Real hardware and other emulators are untested.
- **Saves:** the memory-card format is unchanged, and saves made with this patch reload correctly. Loading saves from the Japanese release or from other patch builds was not tested; back up your saves first. Do not load emulator *save states* made with another version of the game or patch.
