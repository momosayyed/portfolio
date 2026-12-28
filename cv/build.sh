#!/bin/bash
# Construit les deux CV publics, contrôle une page + aucune donnée privée, puis les copie dans public/cv.
set -e; cd "$(dirname "$0")"; python3 make_cv.py; cd build
for l in FR EN; do f=CV-Mohammad-Alsayyed-Ahmad-$l
  xelatex -interaction=nonstopmode -halt-on-error $f.tex >/dev/null
  n=$(pdfinfo $f.pdf | awk '/Pages/{print $2}'); o=$(grep -c 'Overfull \\hbox' $f.log || true)
  bad=$(pdftotext $f.pdf - | python3 ../check_text.py)
  echo "$f pages=$n overfull=$o privé=$bad"; [ "$n" = 1 ] && [ "$o" = 0 ] && [ "$bad" = 0 ]
  cp $f.pdf ../../public/cv/; pdftoppm -r 80 -png -singlefile $f.pdf $f
done
