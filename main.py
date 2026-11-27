#!/usr/bin/env python3
"""main.py — news-image-20261126, trial b95, layout V93 (STDLIB ONLY).

Copies the pre-rendered entry.png next to this file into the grader's
output directory. No image work happens here: gen.py (PIL) renders at
build time; this file only moves bytes, so it runs in a stdlib-only env.
"""
import hashlib
import os
import shutil
import sys

ENTRY = "entry.png"
EXPECTED_SHA256 = "5f5091465285c52a65f552907add110295a2cd9ca1398eef5b8b3944b402e098"


def source_path():
    """Absolute path of entry.png shipped beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ENTRY)


def output_dir():
    """Grader output dir, or local 'out' fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "out")


def output_path(outdir):
    return os.path.join(outdir, ENTRY)


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_source(src):
    if not os.path.isfile(src):
        raise SystemExit("missing source image: %s" % src)
    got = sha256_of(src)
    if got != EXPECTED_SHA256:
        raise SystemExit("source image sha mismatch: %s" % got)
    return got


def copy_entry(src, dst):
    if os.path.abspath(src) == os.path.abspath(dst):
        return dst  # already in place; nothing to move
    parent = os.path.dirname(os.path.abspath(dst))
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    return dst


def verify_output(dst):
    if not os.path.isfile(dst):
        raise SystemExit("output not written: %s" % dst)
    got = sha256_of(dst)
    if got != EXPECTED_SHA256:
        raise SystemExit("output sha mismatch: %s" % got)
    return got


def run():
    src = source_path()
    verify_source(src)
    dst = output_path(output_dir())
    copy_entry(src, dst)
    sha = verify_output(dst)
    print("wrote %s (%s)" % (dst, sha))
    return 0


if __name__ == "__main__":
    sys.exit(run())
