# FAQ

**English** | [Português Brasileiro](pt-BR/FAQ.md) · [Home](README.md) · [Download English 1.0](https://github.com/Crisito87/operation-phoenix/releases/download/v1.0.0/Operation_Phoenix_English_1.0.zip)

**Do I need both patches?** Choose one language and start with the original Japanese disc. To play both, make separate output folders.

**What do I need?** Your own Redump-style 3-track image (`.cue` + 3 `.bin`) of *Bakusō Dekotora Densetsu: Otoko Ippiki Yume Kaidō* (SLPS-01441). For the complete version: Python 3 (numpy, Pillow), Java and jPSXdec. For the core patch only: any BPS patcher. See [installation](INSTALL.md).

**Which dump works?** Only the one whose Track 1 has CRC32 `391f40e1` / SHA-256 `b5949b69407bace7c7007151847eec2cd8d94a89d0d8813a284ce2e748079c69`. Other dumps, revisions, `.iso`, `.chd`, `.pbp` or single-`.bin` images are refused.

**Why a builder instead of one patch file?** The English captions are drawn into the films themselves. A patch for the films would have to contain re-encoded copies of the original footage, and we don't distribute that. The builder decodes the films from **your** disc, adds our captions, re-encodes only the affected frames on your computer, and checks the result against the published checksum.

**Why do I have to download jPSXdec myself?** It is a separate program with its own non-commercial licence; please get it from its author's official release page.

**Can I skip the films?** Yes: apply only the core `.bps`. The game is fully English except the two films, which then play in Japanese. You can run the builder later.

**Are the credits in the ending film translated?** Each credit card gets an English role label (e.g. PROGRAMMING DIRECTOR); the staff names stay in Japanese, in the original order. The sung ending theme is not subtitled.

**Who is KIN-SAN in the cast credits?** Kinta, Bunjiro's partner. The original credit uses his nickname 欽さん (Kin-san); the dialogue uses his name.

**Where can I download the game?** Not here. This project does not provide or link game images.

**Which emulators/hardware work?** Tested with DuckStation and RetroArch + PCSX-ReARMed. Other emulators and real hardware are untested. Reports are welcome.

**Will my saves work?** Saves made with the patched game reload correctly. Saves from the Japanese release or other patch builds were not tested; back up first, and don't load save states made with another version.

**Does RetroAchievements recognise the patched disc?** The main executable is unchanged, so the English disc has the same RetroAchievements identification hash as the Japanese one (`49717dec637764f1458491b932cbc439`). Live service recognition and achievement unlocks were not tested.

**How do I unlock ACROSS JAPAN?** Win a race in the final region of CONQUEST (same as the original game).

**Is this an official release?** No. It is an unofficial, non-commercial fan patch.

**Is it fully tested?** Every campaign and the CONQUEST finale were played to their endings in emulators, with cheat codes speeding up races; some scenes were reached with debugger help. Not every dialogue branch was seen. See [known issues](KNOWN_ISSUES.md).

**Did a human translate this?** Cris directed the localization. Translation, engineering and verification were AI-assisted (mainly Claude by Anthropic, with OpenAI models, including Íris/ChatGPT, in planning, review and QA coordination). It has not been reviewed by a human Japanese translator.

**Does the patch change the game's code?** The main executable is unchanged. Five bytes in two overlay files adjust label layout. No gameplay changes are intended.

**I found a bug / a bad line.** Open an issue with the "Bug report" form: [GitHub Issues](https://github.com/Crisito87/operation-phoenix/issues/new?template=bug_report.yml). Please don't attach game files.
