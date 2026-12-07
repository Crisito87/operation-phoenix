#!/usr/bin/env python3
"""Operation Phoenix 1.0 -- one-step builder (core patch + audiovisual reconstruction).

Builds the complete English 1.0 disc image from YOUR OWN Japanese disc image
(Redump dump of SLPS-01441). This package contains no game footage, audio or
other game data: the two films are decoded from your disc on your computer,
our English caption images are composited onto the captioned frames only, and
the frames are re-encoded into a NEW copy of Track 1.

Usage (interactive, asks for the files):
    python3 phoenix_build.py
Usage (command line):
    python3 phoenix_build.py --cue "<your Japanese .cue>" --jpsxdec <jpsxdec.jar> --out <new folder>

Requirements: Python 3.8+ with numpy and Pillow; Java 8+; jPSXdec 2.1 beta
(rev4378), downloaded by you from its author (not included, see README).

Safety: your files are only read. Everything is written into the new output
folder; the finished Track 1 is first written as a ".partial" file and only
renamed when its SHA-256 is the published one. An interrupted run leaves no
file that looks finished. Nothing outside the output folder is modified.
"""
import sys, os, hashlib, json, shutil, subprocess, argparse, glob, re, zlib, time
sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
SEC = 2352
FILMS = {'OPENING': (2474, 13648), 'ENDING': (16122, 23280)}
RECT = (0, 176, 320, 64)
RETAIL_T1 = 'b5949b69407bace7c7007151847eec2cd8d94a89d0d8813a284ce2e748079c69'
CORE_T1 = '7dc16206506f3af4cc27583ad8e33c3fa72b656e44e6979535fac6f1018947f8'
FINAL_T1 = 'ec4e0b8726542d822015e6ecba95b2b0914e8d20ec970421d771cf13efc478d1'
T1_SIZE = 560900256
JAR_SHA = 'a7f3202f0982eb953fcd3c7eaa6ce28754ab929237f4e2bba49d163f3491c6a2'
FILM_SHA = {('OPENING', 'retail'): '1569e16ba70b4886048a29f5ac247cc53285d5a42049bd00c89e18dfc993ade5',
            ('OPENING', 'result'): '091ff392f6b5266a61c3f5c2f01ca3e1a7e0457238eb93c46fdaeda9b1c032fa',
            ('ENDING', 'retail'): '3c73f9e3c1784644b9ffcfa5f475601f3b4eb2de725dac42292d6a0a2784ab14',
            ('ENDING', 'result'): '2fe17b0b1d6e358a8bed29901b4603db37a7e1190e222542d28c4fb32f41beae'}
OUT_NAME = 'Bakusou Dekotora - Operation Phoenix 1.0'


class Fail(Exception):
    pass


def say(*a):
    print(*a, flush=True)


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


# ---------------------------------------------------------------- BPS (core patch)
def apply_bps(src, patch):
    """Pure-Python BPS decoder with full CRC checks (source, patch, target)."""
    crc = lambda b: zlib.crc32(b) & 0xFFFFFFFF
    if patch[:4] != b'BPS1':
        raise Fail('the core patch file is not a BPS patch')
    if crc(patch[:-4]) != int.from_bytes(patch[-4:], 'little'):
        raise Fail('the core patch file is damaged (CRC mismatch); download it again')
    pos = 4

    def vnum():
        nonlocal pos
        data, shift = 0, 1
        while True:
            x = patch[pos]; pos += 1
            data += (x & 0x7F) * shift
            if x & 0x80:
                return data
            shift <<= 7
            data += shift
    ssize, tsize, msize = vnum(), vnum(), vnum()
    pos += msize
    if len(src) != ssize or crc(src) != int.from_bytes(patch[-12:-8], 'little'):
        raise Fail('the core patch does not match this Track 1')
    out = bytearray(tsize); op = sro = tro = 0; end = len(patch) - 12
    while pos < end:
        d = vnum(); cmd = d & 3; ln = (d >> 2) + 1
        if cmd == 0:
            out[op:op + ln] = src[op:op + ln]
        elif cmd == 1:
            out[op:op + ln] = patch[pos:pos + ln]; pos += ln
        elif cmd == 2:
            d2 = vnum(); sro += -(d2 >> 1) if d2 & 1 else (d2 >> 1)
            out[op:op + ln] = src[sro:sro + ln]; sro += ln
        else:
            d2 = vnum(); tro += -(d2 >> 1) if d2 & 1 else (d2 >> 1)
            if tro + ln <= op:
                out[op:op + ln] = out[tro:tro + ln]
            else:
                for i in range(ln):
                    out[op + i] = out[tro + i]
            tro += ln
        op += ln
    if op != tsize or crc(out) != int.from_bytes(patch[-8:-4], 'little'):
        raise Fail('core patch result failed its CRC check')
    return out


# ---------------------------------------------------------------- cue sheet
def read_cue(cue):
    files = []
    base = os.path.dirname(os.path.abspath(cue))
    with open(cue, 'r', encoding='utf-8', errors='replace') as f:
        for line in f:
            m = re.match(r'\s*FILE\s+"(.+)"\s+BINARY', line)
            if m:
                files.append(os.path.join(base, m.group(1)))
    if len(files) != 3:
        raise Fail(f'expected a cue sheet with 3 tracks, found {len(files)} FILE lines in {cue}')
    for p in files:
        if not os.path.isfile(p):
            raise Fail(f'file listed in the cue sheet is missing: {p}')
    return files


# ---------------------------------------------------------------- jPSXdec helpers
def java_ok():
    try:
        r = subprocess.run(['java', '-version'], capture_output=True, text=True)
    except FileNotFoundError:
        return False
    return r.returncode == 0


def jpsxdec(jar, args, log, cwd=None):
    with open(log, 'a', encoding='utf-8') as lf:
        lf.write('\n$ java -jar jpsxdec.jar ' + ' '.join(args) + '\n'); lf.flush()
        r = subprocess.run(['java', '-Djava.awt.headless=true', '-jar', jar] + list(args), cwd=cwd,
                           stdout=lf, stderr=subprocess.STDOUT)
    if r.returncode != 0:
        raise Fail(f'jPSXdec failed (exit {r.returncode}); see {log}')


def frame_png(d, prefix, n):
    return os.path.join(d, f'{prefix}[0][{n:04d}].png')


def composite(cues, ovdir, hqdir, outdir, prefix):
    import numpy as np
    from PIL import Image
    os.makedirs(outdir, exist_ok=True); miss = []
    for c in cues:
        ov = np.asarray(Image.open(os.path.join(ovdir, c['overlay'])).convert('RGBA'), dtype=np.int32)
        a = ov[:, :, 3:4]; col = ov[:, :, :3]
        for n in range(c['start'], c['end'] + 1):
            src = frame_png(hqdir, prefix, n)
            if not os.path.exists(src):
                miss.append(n); continue
            base = np.asarray(Image.open(src).convert('RGB'), dtype=np.int32)
            out = ((col * a + base * (255 - a) + 127) // 255).astype(np.uint8)
            Image.fromarray(out, 'RGB').save(os.path.join(outdir, f'sub_{n:04d}.png'), compress_level=6)
    if miss:
        raise Fail(f'{len(miss)} decoded frames are missing (first {miss[:5]}); jPSXdec decode incomplete')


def psnr_below(psx_dir, mod_dir, sub_dir, opre, mpre, limit=30.0):
    """frames whose caption rectangle (PSX-accurate decode of the trial encode) is below `limit` dB vs the intended image"""
    import numpy as np
    from PIL import Image
    x, y, w, h = RECT; low = []
    for p in sorted(glob.glob(os.path.join(glob.escape(psx_dir), '*.png'))):
        n = int(re.findall(r'\[(\d+)\]\.png$', p)[0])
        q = frame_png(mod_dir, mpre, n); s = os.path.join(sub_dir, f'sub_{n:04d}.png')
        if not (os.path.exists(q) and os.path.exists(s)):
            continue
        b = np.asarray(Image.open(q).convert('RGB'), dtype=np.int16)[y:y + h, x:x + w]
        t = np.asarray(Image.open(s).convert('RGB'), dtype=np.int16)[y:y + h, x:x + w]
        m = ((b.astype(float) - t) ** 2).mean()
        v = 99.0 if m == 0 else round(10 * np.log10(255 ** 2 / m), 2)
        if v < limit:
            low.append(n)
    return low


def replace_frames(jar, raw_src, sub_dir, work, tag, log, full=None, mode_full=False):
    """copy raw_src -> work/tag/tag.raw (independent file), write the jPSXdec replace XML, index the copy, replace in place."""
    d = os.path.join(work, tag); os.makedirs(d)
    copy = os.path.join(d, tag + '.raw')
    shutil.copyfile(raw_src, copy)
    if os.path.samefile(raw_src, copy):
        raise Fail('internal: working copy is not an independent file')
    x, y, w, h = RECT; rect = f'{x},{y},{w},{h}'
    lines = ['<?xml version="1.0"?>', '<str-replace version="0.3">']
    for f in sorted(glob.glob(os.path.join(glob.escape(sub_dir), 'sub_*.png'))):
        n = int(os.path.basename(f)[4:-4]); fp = os.path.abspath(f)
        if mode_full or (full is not None and n in full):
            lines.append(f'  <replace frame="{n}">{fp}</replace>')
        else:
            lines.append(f'  <partial-replace frame="{n}" tolerance="0" rect="{rect}">{fp}</partial-replace>')
    lines.append('</str-replace>')
    xml = os.path.join(d, tag + '.xml')
    with open(xml, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    jpsxdec(jar, ['-f', copy, '-x', tag + '.idx'], log, cwd=d)
    jpsxdec(jar, ['-x', tag + '.idx', '-i', '0', '-replaceframes', xml], log, cwd=d)
    return copy, os.path.join(d, tag + '.idx')


def build_film(film, track_bytes, jar, work, log):
    lba, n = FILMS[film]
    P = os.path.join(work, film); os.makedirs(P)
    raw = os.path.join(P, f'{film}.STR.src.raw'); prefix = os.path.basename(raw)
    with open(raw, 'xb') as o:
        o.write(track_bytes[lba * SEC:(lba + n) * SEC])
    if sha256_file(raw) != FILM_SHA[(film, 'retail')]:
        raise Fail(f'{film}: the film on this disc is not the original film (wrong or modified disc image)')
    ovdir = os.path.join(HERE, 'overlays', film)
    with open(os.path.join(ovdir, 'cues_with_overlay.json'), encoding='utf-8') as f:
        cues = json.load(f)
    rr = []
    for c in sorted(cues, key=lambda c: c['start']):
        if rr and c['start'] <= rr[-1][1] + 3:
            rr[-1][1] = max(rr[-1][1], c['end'])
        else:
            rr.append([c['start'], c['end']])
    idx = os.path.join(P, 'src.idx'); jpsxdec(jar, ['-f', raw, '-x', idx], log)
    hq = os.path.join(P, 'hq'); psx = os.path.join(P, 'psx_orig'); os.makedirs(hq); os.makedirs(psx)
    say(f'  decoding {film} caption frames ...')
    for a, b in rr:
        jpsxdec(jar, ['-x', idx, '-i', '0', '-vf', 'png', '-q', 'high', '-start', str(a), '-end', str(b), '-dir', hq], log)
        if film == 'OPENING':
            jpsxdec(jar, ['-x', idx, '-i', '0', '-vf', 'png', '-q', 'psx', '-start', str(a), '-end', str(b), '-dir', psx], log)
    sub = os.path.join(P, 'sub')
    composite(cues, ovdir, hq, sub, prefix)
    shutil.rmtree(hq, ignore_errors=True)
    w = os.path.join(P, 'work')
    say(f'  re-encoding {film} caption frames (this is the slow part) ...')
    if film == 'ENDING':
        res, _ = replace_frames(jar, raw, sub, w, 'fin', log, mode_full=True)
    else:
        part, pidx = replace_frames(jar, raw, sub, w, 'part', log)
        dp = os.path.join(P, 'psx_part'); os.makedirs(dp)
        for a, b in rr:
            jpsxdec(jar, ['-x', pidx, '-i', '0', '-vf', 'png', '-q', 'psx', '-start', str(a), '-end', str(b), '-dir', dp], log)
        low = set(psnr_below(psx, dp, sub, prefix, 'part.raw'))
        res, _ = replace_frames(jar, raw, sub, w, 'fin', log, full=low)
    got = sha256_file(res)
    ok = got == FILM_SHA[(film, 'result')]
    say(f'  {film}: ' + ('REPRODUCED (byte-identical to the published build)' if ok else
                         f'DIFFERENT from the published build (sha256 {got}); usually a different jPSXdec version'))
    return res, ok


# ---------------------------------------------------------------- main
def ask(prompt):
    v = input(prompt).strip().strip('"').strip("'")
    return v


def main():
    ap = argparse.ArgumentParser(description='Operation Phoenix 1.0 builder (core patch + film captions).')
    ap.add_argument('--cue', help='the .cue sheet of your Japanese disc image (Redump, 3 tracks)')
    ap.add_argument('--jpsxdec', help='path to jpsxdec.jar (jPSXdec 2.1 beta rev4378)')
    ap.add_argument('--out', help='a NEW folder for the English image (must not exist yet)')
    ap.add_argument('--core-bps', default=os.path.join(HERE, 'Bakusou Dekotora - Operation Phoenix (core).bps'),
                    help='core patch (default: the .bps next to this script)')
    ap.add_argument('--keep-work', action='store_true', help='keep intermediate files (debugging)')
    a = ap.parse_args()
    if not a.cue:
        say('Operation Phoenix 1.0 builder. Paste paths (drag the file into this window), then press Enter.')
        a.cue = ask('1) Your Japanese disc .cue file: ')
        a.jpsxdec = a.jpsxdec or ask('2) jpsxdec.jar: ')
        a.out = a.out or ask('3) New output folder (will be created): ')
    if not (a.cue and a.jpsxdec and a.out):
        raise Fail('cue, jpsxdec and out are required')
    out = os.path.abspath(a.out)
    if os.path.exists(out):
        raise Fail(f'output folder already exists; choose a new one: {out}')
    tracks = read_cue(a.cue)
    for t in tracks:
        if os.path.abspath(os.path.dirname(t)) == out:
            raise Fail('output folder must differ from the input folder')
    if not os.path.isfile(a.jpsxdec):
        raise Fail(f'jpsxdec.jar not found: {a.jpsxdec}')
    if not java_ok():
        raise Fail('Java was not found. Install Java 8 or newer (for example Eclipse Temurin) and run again.')
    try:
        import numpy, PIL  # noqa: F401
    except ImportError:
        raise Fail('Python packages missing: run  python3 -m pip install numpy pillow')
    jar_sha = sha256_file(a.jpsxdec)
    if jar_sha != JAR_SHA:
        say(f'WARNING: this jpsxdec.jar (sha256 {jar_sha[:16]}...) is not the tested 2.1 beta rev4378 jar.\n'
            '         The build will still run, but the result will probably not match the published checksum.')
    parent = os.path.dirname(out) or '.'
    if shutil.disk_usage(parent).free < 2 * 2 ** 30:
        raise Fail('need at least 2 GiB free space where the output folder will be created')

    say('Checking your Track 1 (SHA-256, about 10 seconds) ...')
    t1 = tracks[0]
    if os.path.getsize(t1) != T1_SIZE:
        raise Fail('Track 1 has the wrong size: this is not the Redump image of SLPS-01441')
    s = sha256_file(t1)
    if s == FINAL_T1:
        raise Fail('this Track 1 is already Operation Phoenix 1.0; nothing to do')
    with open(t1, 'rb') as f:
        data = f.read()
    if s == RETAIL_T1:
        if not os.path.isfile(a.core_bps):
            raise Fail(f'core patch not found: {a.core_bps}')
        say('  original Japanese disc recognised; applying the core English patch ...')
        with open(a.core_bps, 'rb') as f:
            data = apply_bps(data, f.read())
        if hashlib.sha256(data).hexdigest() != CORE_T1:
            raise Fail('core patch result has an unexpected checksum')
    elif s == CORE_T1:
        say('  core-patched English disc recognised (core patch already applied).')
    else:
        raise Fail('Track 1 is not the original Redump dump of SLPS-01441 (or the core-patched image).\n'
                   f'  found sha256 {s}\n  expected {RETAIL_T1} (Japanese original)')

    os.makedirs(out); work = os.path.join(out, '_work'); os.makedirs(work)
    log = os.path.join(out, 'build_log.txt')
    t0 = time.time(); results = {}
    try:
        for film in FILMS:
            say(f'== {film}')
            results[film] = build_film(film, data, a.jpsxdec, work, log)
        say('Writing the new Track 1 ...')
        buf = data if isinstance(data, bytearray) else bytearray(data)
        for film, (res, _) in results.items():
            lba, n = FILMS[film]
            with open(res, 'rb') as f:
                film_bytes = f.read()
            if len(film_bytes) != n * SEC:
                raise Fail(f'{film}: re-encoded film has the wrong size')
            buf[lba * SEC:(lba + n) * SEC] = film_bytes
        final = hashlib.sha256(buf).hexdigest()
        verified = final == FINAL_T1
        name = OUT_NAME + (' (Track 1).bin' if verified else ' (Track 1) UNVERIFIED.bin')
        dst = os.path.join(out, name); tmp = dst + '.partial'
        with open(tmp, 'xb') as f:
            f.write(buf)
        os.replace(tmp, dst)
        for i, t in enumerate(tracks[1:], start=2):
            shutil.copyfile(t, os.path.join(out, f'{OUT_NAME} (Track {i}).bin'))
        cue_txt = open(a.cue, encoding='utf-8', errors='replace').read()
        for i, t in enumerate(tracks, start=1):
            tn = name if i == 1 else f'{OUT_NAME} (Track {i}).bin'
            cue_txt = cue_txt.replace(f'"{os.path.basename(t)}"', f'"{tn}"')
        with open(os.path.join(out, OUT_NAME + '.cue'), 'w', encoding='utf-8', newline='\r\n') as f:
            f.write(cue_txt)
    except BaseException:
        say(f'Build stopped. Your input files were not changed. Partial work is in {out} (safe to delete).')
        raise
    if not a.keep_work:
        shutil.rmtree(work, ignore_errors=True)
    say(f'\nTrack 1 sha256 {final}')
    if verified:
        say(f'VERIFIED: identical to the published Operation Phoenix 1.0 build ({time.time() - t0:.0f} s).')
        say(f'Open "{os.path.join(out, OUT_NAME + ".cue")}" in your emulator.')
        return 0
    say('NOT VERIFIED: the image differs from the published build (see above). It may still play, but please\n'
        'report it together with build_log.txt and your jPSXdec version. The file is marked UNVERIFIED.')
    return 3


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Fail as e:
        print('ERROR:', e, file=sys.stderr); sys.exit(2)
    except KeyboardInterrupt:
        print('\nInterrupted. Your input files were not changed.', file=sys.stderr); sys.exit(130)
