#!/bin/bash
# Commit öncesi denetim: sözdizimi, JSON, testler, gizli bilgi, müşteri verisi.
# İsteğe bağlı kişisel desen dosyası (her satırda bir düzenli ifade): $GIZLI_DESENLER
# ya da ~/.config/reklam-sistemi/gizli-desenler.txt
set -uo pipefail
cd "$(dirname "$0")" || exit 1
export PYTHONDONTWRITEBYTECODE=1
KALDI=0
sonuc() { if [ "$1" = 0 ]; then echo "GEÇTİ  $2"; else echo "KALDI  $2"; KALDI=1; fi; }

bash -n kurulum.sh && bash -n dogrula.sh; sonuc $? "kabuk sözdizimi"

python3 - <<'PY'
import ast, json, re, sys
from pathlib import Path
hata = []
dosyalar = [p for p in Path(".").rglob("*") if p.is_file() and ".git" not in p.parts]
for p in dosyalar:
    try:
        if p.suffix == ".json":
            json.loads(p.read_text(encoding="utf-8"))
        elif p.suffix == ".py" or p == Path("bin/reklam"):
            ast.parse(p.read_text(encoding="utf-8"))
        elif p.suffix == ".md":
            for h in re.findall(r"\]\((?!https?:|#)([^)#]+)", p.read_text(encoding="utf-8")):
                if not (p.parent / h).exists():
                    hata.append(f"{p}: kırık bağlantı {h}")
    except (ValueError, SyntaxError) as e:
        hata.append(f"{p}: {e}")
print("\n".join(hata), end="\n" if hata else "")
sys.exit(bool(hata))
PY
sonuc $? "JSON, Python ve belge bağlantıları"

python3 -m unittest discover -s testler 2>&1 | tail -4; sonuc "${PIPESTATUS[0]}" "testler"

# grep: 0 bulundu, 1 temiz, 2 hata. Yalnız 1 geçer.
tara() { grep -rnIE --exclude-dir=.git --exclude=dogrula.sh "$@" .; [ $? = 1 ]; }
tara 'EAA[A-Za-z0-9]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,}|act_[0-9]{6,}|/Users/[A-Za-z]|[A-Za-z0-9._%+-]+@(gmail|icloud|hotmail|outlook)\.'
sonuc $? "anahtar, hesap numarası, kişisel yol"

D="${GIZLI_DESENLER:-$HOME/.config/reklam-sistemi/gizli-desenler.txt}"
if [ -f "$D" ]; then
  T="$(mktemp)"; grep -vE '^[[:space:]]*(#|$)' "$D" > "$T"
  if [ -s "$T" ]; then tara -i -f "$T"; sonuc $? "kişisel desenler"; else echo "ATLANDI desen dosyası boş"; fi
  rm -f "$T"
else
  echo "ATLANDI kişisel desenler (dosya yok: $D)"
fi

[ "$(find ornek -mindepth 1 -maxdepth 1 ! -name '.*' | wc -l | tr -d ' ')" = 1 ] && [ -d ornek/kahve-ornegi ]
sonuc $? "ornek/ içinde yalnız kurgusal müşteri var"

[ "$KALDI" = 0 ] && echo "SONUÇ: GEÇTİ" || echo "SONUÇ: KALDI"
exit "$KALDI"
