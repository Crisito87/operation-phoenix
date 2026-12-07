# Operation Phoenix — English patch for *Bakusō Dekotora Densetsu: Otoko Ippiki Yume Kaidō* (PS1)

[**Download 1.0**](https://github.com/Crisito87/operation-phoenix/releases/tag/v1.0.0) · [Report a bug](https://github.com/Crisito87/operation-phoenix/issues) · [Install](INSTALL.md) · [FAQ](FAQ.md) · [Known issues](KNOWN_ISSUES.md)

An unofficial, non-commercial fan translation of the 1998 PlayStation game *爆走デコトラ伝説 男一匹夢街道* (serial **SLPS-01441**, developed and published by Human Entertainment).
The download contains only patch data, our own caption images and scripts, and documentation: **no game, disc image, film footage, audio or extracted game data**. You need your own Redump-style 3-track image.

## Screenshots
<table>
<tr><td width="50%" align="center"><img src="images/race-art-truck.png" alt="Race intro" width="100%"><br><sub>Race intro</sub></td><td width="50%" align="center"><img src="images/main-menu.png" alt="Main menu" width="100%"><br><sub>Main menu</sub></td></tr>
<tr><td width="50%" align="center"><img src="images/story-dialogue.png" alt="Story dialogue" width="100%"><br><sub>Story dialogue</sub></td><td width="50%" align="center"><img src="images/story-choice.png" alt="Story choices" width="100%"><br><sub>Story choices</sub></td></tr>
<tr><td width="50%" align="center"><img src="images/parts-shop.png" alt="Parts Shop" width="100%"><br><sub>Parts Shop</sub></td><td width="50%" align="center"><img src="images/paint-art.png" alt="Truck paint art" width="100%"><br><sub>Truck paint art</sub></td></tr>
<tr><td width="50%" align="center"><img src="images/conquest-route.png" alt="Conquest" width="100%"><br><sub>Conquest</sub></td><td width="50%" align="center"><img src="images/racing.png" alt="Racing" width="100%"><br><sub>Racing</sub></td></tr>
</table>

## Gameplay video
[**Watch on YouTube: Operation Phoenix 1.0 English gameplay, no commentary**](https://youtu.be/hr3cepgvkdk) (about 26 minutes; scripted controller input, tool-assisted racing).

## Status at a glance
| | |
|---|---|
| Translated | Three ROAD TO GLORY campaigns, CONQUEST, SHOWDOWN, BRAIN BATTLE, PARTS SHOP, menus, HUD, results, options, name entry, memory-card screens, in-game staff credits |
| Films | OPENING: English captions. ENDING: an English role label under each of the 28 credit cards; the names stay in Japanese. Voices, music and the sung ending theme are original and untranslated |
| Not translated | Painted truck artwork, headboard plaques, a few native vehicle names, the name-entry kana/kanji grids |
| Executable | `SLPS_014.41` unchanged (same RetroAchievements identification hash as the Japanese disc); five overlay bytes adjust label layout |
| Tested | DuckStation (all three campaigns and the CONQUEST finale to their endings, assisted by cheat codes for races) and RetroArch + PCSX-ReARMed (films, saves, CONQUEST finale). The project lead also played the release build and approved it. Not every branch was seen; see [KNOWN_ISSUES.md](KNOWN_ISSUES.md) |
| Not tested | Real hardware, other emulators, saves from the Japanese release or other builds; the builder on Windows or macOS |
| Across Japan | Unlocks after winning a race in CONQUEST's final region (same as the original game) |

## Download
**[Operation_Phoenix_English_1.0.zip](https://github.com/Crisito87/operation-phoenix/releases/download/v1.0.0/Operation_Phoenix_English_1.0.zip)** (patch and builder; you supply your own disc image). [Release notes and checksum](https://github.com/Crisito87/operation-phoenix/releases/tag/v1.0.0).

## Two ways to install
1. **Complete (recommended): one-step builder.** Download `Operation_Phoenix_English_1.0.zip`, install Python 3 (with numpy and Pillow), Java, and jPSXdec from its author. Run the builder in the ZIP's `builder` folder and point it at your Japanese `.cue`. A few minutes later you have the complete English image, films included, checked against the published checksum. See [INSTALL.md](INSTALL.md#a-complete-build).
2. **Core patch only.** Apply `builder/Bakusou Dekotora - Operation Phoenix (core).bps` (same ZIP) to Track 1 with any BPS patcher (Floating IPS, RomPatcher.js). Everything is in English except the two films, which stay Japanese. You can add the films later with the builder.

| | SHA-256 of Track 1 |
|---|---|
| Your Japanese source (Redump) | `b5949b69407bace7c7007151847eec2cd8d94a89d0d8813a284ce2e748079c69` (CRC32 `391f40e1`) |
| Core patch only | `7dc16206506f3af4cc27583ad8e33c3fa72b656e44e6979535fac6f1018947f8` (CRC32 `99cbf33e`) |
| **Complete 1.0** | `ec4e0b8726542d822015e6ecba95b2b0914e8d20ec970421d771cf13efc478d1` (CRC32 `bbf742a4`) |

## AI assistance
**Cris** led the project and directed the localization. Translation, reverse engineering, implementation and automated QA were AI-assisted, mainly by **Claude (Anthropic)**; **Íris (ChatGPT / OpenAI)** supported planning, localization strategy and QA coordination, and OpenAI models took part in earlier editorial review. **The text has not been reviewed by a human Japanese translator.** Neither Anthropic nor OpenAI endorses this project. See [CREDITS.md](CREDITS.md).

## Credits and licence
See [CREDITS.md](CREDITS.md) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Licensing of our own contributions: [LICENSES.md](LICENSES.md).

## Bug reports
Use [GitHub Issues](https://github.com/Crisito87/operation-phoenix/issues) with the bug-report form (game serial, patch version, Track 1 SHA-256, emulator/hardware, steps, screenshots). **Never attach game images, films or extracted game files.**

*This project is not affiliated with or endorsed by Human Entertainment or any rights holder.*
