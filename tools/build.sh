#!/bin/sh
# A jegyzet és a kiegészítők PDF-jének elkészítése.
# használat: sh tools/build.sh
set -e
cd "$(dirname "$0")/.."
# A PDF-ben a fájlokra mutató hivatkozások a kiadás címkéjére mutatnak; a verzió a CHANGELOG legfelső bejegyzése.
V=$(sed -n 's/^## \[\([0-9.]*\)\].*/\1/p' CHANGELOG.md | head -n 1)
BASE="https://github.com/JuhaszZoltan/PythonBasics2026/blob/v$V/"
sh tools/pdf/build_collection.sh python-notes.md \
  "Python programozási alapok" "Jegyzet az ágazati alapvizsgához" "Python programozási alapok" "$BASE"
echo "kész: python-notes.pdf"
sh tools/pdf/build_collection.sh python-appendices.md \
  "Python programozási alapok: kiegészítők" "Kihívások, klasszikus példák, teknőcgrafika, pythonosabban, vizsgafeladat-gyűjtemény" "Python programozási alapok: kiegészítők" "$BASE"
echo "kész: python-appendices.pdf"
