#!/bin/sh
# A jegyzet és a kiegészítők PDF-jének elkészítése.
# használat: sh tools/build.sh
set -e
cd "$(dirname "$0")/.."
sh tools/pdf/build_collection.sh python-notes.md \
  "Python programozási alapok" "Jegyzet az ágazati alapvizsgához" "Python programozási alapok"
echo "kész: python-notes.pdf"
sh tools/pdf/build_collection.sh python-appendices.md \
  "Python programozási alapok: kiegészítők" "Kihívások, klasszikus példák, teknőcgrafika, pythonosabban, vizsgamegoldások, vizsgafeladat-gyűjtemény" "Python programozási alapok: kiegészítők"
echo "kész: python-appendices.pdf"
