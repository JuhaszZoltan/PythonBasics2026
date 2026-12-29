#!/bin/sh
# A kiadás letölthető fájljai a release mappába: a két PDF, a feladatok fájljai és a vizsgamegoldások egy zipben,
# és a tizenöt nyomtatható vizsgafeladatsor egy másik zipben, saját mappában, a fájljaikkal együtt.
# használat: sh tools/release.sh 1.0.0
# A feladatok zipje a legutóbbi commit data és samples mappájából készül (git archive).
set -e
cd "$(dirname "$0")/.."
V="$1"
if [ -z "$V" ]; then echo "használat: sh tools/release.sh <verzió, például 1.0.0>"; exit 1; fi
sh tools/build.sh
mkdir -p release
cp python-notes.pdf "release/PythonBasicsNotes2026ByJZv$V.pdf"
cp python-appendices.pdf "release/PythonBasicsExtras2026ByJZv$V.pdf"
git archive --format=zip -o "release/PythonBasicsFiles2026ByJZv$V.zip" HEAD data samples
python3 tools/exam_sheets.py release/exam-sheets --zip "release/PythonBasicsExams2026ByJZv$V.zip"
ls -l release
