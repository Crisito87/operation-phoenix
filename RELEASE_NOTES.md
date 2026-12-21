## Operation Phoenix 1.0

**English** | [Português Brasileiro](pt-BR/RELEASE_NOTES.md) · [Home](README.md) · [Download English 1.0](https://github.com/Crisito87/operation-phoenix/releases/download/v1.0.0/Operation_Phoenix_English_1.0.zip)

Unofficial, non-commercial English fan-translation patch for **Bakusō Dekotora Densetsu: Otoko Ippiki Yume Kaidō** (爆走デコトラ伝説 男一匹夢街道), PlayStation, Japan, serial **SLPS-01441**.
Patch data and tools only: you need your own Redump-style 3-track image of the game. No game data, footage or audio is included.

### What's new in 1.0
* **Localized films.** The opening film has English captions; the ending film shows an English role label under each of its 28 credit cards. Names, voices, music and the sung theme are unchanged.
* **One-step builder** for Windows, macOS and Linux. It identifies your disc, applies the English patch, builds the localized films on your computer from your own disc, and verifies the result against the published checksum.
* The English text and graphics are unchanged since the last internal beta (R3.1-beta).

### Download

[English release](https://github.com/Crisito87/operation-phoenix/releases/tag/v1.0.0) · [Download the English ZIP](https://github.com/Crisito87/operation-phoenix/releases/download/v1.0.0/Operation_Phoenix_English_1.0.zip)

`Operation_Phoenix_English_1.0.zip` contains the builder (`builder/phoenix_build.py` and launchers), the core `.bps`, our caption images and timings, and the documentation. It contains no game data from the films, no audio and no disc image.
Unzip it, read [INSTALL.md](INSTALL.md), and run the launcher in `builder/`. To skip the films, apply `builder/Bakusou Dekotora - Operation Phoenix (core).bps` with any BPS patcher.

### Checksums (Track 1, 560900256 bytes)
| | CRC32 | SHA-256 |
|---|---|---|
| Source (Redump) | `391f40e1` | `b5949b69407bace7c7007151847eec2cd8d94a89d0d8813a284ce2e748079c69` |
| Core patch only | `99cbf33e` | `7dc16206506f3af4cc27583ad8e33c3fa72b656e44e6979535fac6f1018947f8` |
| **Complete 1.0** | `bbf742a4` | `ec4e0b8726542d822015e6ecba95b2b0914e8d20ec970421d771cf13efc478d1` |

Core `.bps`: 1240011 bytes, SHA-256 `8864f4adf45dc4bd6951f2688a9906c2ceaf6c7ff2a982abf5146f4b95fa8950`. Tracks 2 and 3 are used unchanged.

### Requirements for the builder
Python 3.8+ with numpy and Pillow · Java 8+ · jPSXdec 2.1 beta (rev4378) from its author (separate non-commercial licence, not included) · about 2 GB free space.
Tested on Linux. Windows and macOS launchers are included, but these platforms have not yet been tested with the builder.

### Testing, honestly
* The project lead played the release build and approved it for 1.0.
* Patch and builder output reproduced byte-for-byte with independent tools; disc structure, EDC/ECC and film streams (frame counts, audio) checked against the original.
* Played in **DuckStation** and **RetroArch + PCSX-ReARMed**: all three campaigns, the CONQUEST finale and the ending film, saving and reloading. Cheat codes sped up races, and some story positions were reached with debugger help. Not every dialogue branch was seen.
* **Not tested:** real hardware, other emulators, saves from the Japanese release or other builds.

### Credits and AI assistance
**Cris** led the project and directed the localization. Translation, reverse engineering, implementation and automated QA were AI-assisted, mainly by **Claude (Anthropic)**; **Íris (ChatGPT / OpenAI)** supported planning, localization strategy and QA coordination, and OpenAI models took part in earlier editorial review. **The text has not been reviewed by a human Japanese translator.** Neither Anthropic nor OpenAI endorses this project.

### Licence
MIT for our scripts and tools; CC BY-NC 4.0 for our documentation and localization contributions, only as far as we hold the rights. The game and third-party software are excluded. See [LICENSES.md](LICENSES.md).

### Reporting bugs
Open an issue: [GitHub Issues](https://github.com/Crisito87/operation-phoenix/issues/new?template=bug_report.yml) (use the "Bug report" form). Known limitations: [KNOWN_ISSUES.md](KNOWN_ISSUES.md).
