#!/bin/bash
# Skill'i ve komutu bu repoya sembolik bağlarla kurar. Var olan yabancı dosyanın üstüne yazmaz.
#   ./kurulum.sh            skill + reklam komutu
#   ./kurulum.sh --kanca    ayrıca yayın kilidini ~/.claude/settings.json'a ekler (önce yedek alır)
#   ./kurulum.sh --mcp      ayrıca Meta'nın resmî bağlantısını ekler
#   ./kurulum.sh --kuru     hiçbir şey değiştirmeden ne yapacağını yazar
set -euo pipefail
REPO="$(cd "$(dirname "$0")" && pwd -P)"
KANCA=0 MCP=0 KURU=0
for a in "$@"; do
  case "$a" in
    --kanca) KANCA=1 ;;
    --mcp) MCP=1 ;;
    --kuru) KURU=1 ;;
    *) sed -n '2,6p' "$0"; exit 2 ;;
  esac
done

bagla() {
  local kaynak="$1" hedef="$2"
  if [ -L "$hedef" ] && [ "$(readlink "$hedef")" = "$kaynak" ]; then echo "tamam   $hedef"; return; fi
  if [ -e "$hedef" ] || [ -L "$hedef" ]; then echo "DURDU: $hedef zaten var, üstüne yazılmadı." >&2; exit 1; fi
  echo "bağla   $hedef -> $kaynak"
  [ "$KURU" = 1 ] || { mkdir -p "$(dirname "$hedef")"; ln -s "$kaynak" "$hedef"; }
}
bagla "$REPO/skills/reklam" "$HOME/.claude/skills/reklam"
bagla "$REPO/bin/reklam" "$HOME/.local/bin/reklam"

if [ "$KANCA" = 1 ]; then
  KURU=$KURU python3 - "$REPO/kancalar/reklam_kilidi.py" <<'PY'
import json, os, shlex, shutil, sys, time
from pathlib import Path
yol = Path.home() / ".claude/settings.json"
komut = "python3 " + shlex.quote(sys.argv[1])
ayar = json.loads(yol.read_text(encoding="utf-8")) if yol.exists() else {}
liste = ayar.setdefault("hooks", {}).setdefault("PreToolUse", [])
if any(h.get("command") == komut for g in liste for h in g.get("hooks", [])):
    print("tamam   yayın kilidi zaten kurulu")
elif os.environ["KURU"] == "1":
    print(f"ekle    yayın kilidi -> {yol}")
else:
    if yol.exists():
        yedek = yol.with_name(f"settings.json.yedek-{time.strftime('%Y%m%d-%H%M%S')}")
        shutil.copy2(yol, yedek)
        print(f"yedek   {yedek}")
    liste.append({"matcher": "mcp__.*__ads_.*", "hooks": [{"type": "command", "command": komut}]})
    yol.parent.mkdir(parents=True, exist_ok=True)
    gecici = yol.with_name("settings.json.gecici")
    gecici.write_text(json.dumps(ayar, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(gecici, yol.resolve())
    print(f"eklendi yayın kilidi -> {yol}")
PY
fi

if [ "$MCP" = 1 ]; then
  if [ "$KURU" = 1 ]; then
    echo "ekle    meta-ads MCP bağlantısı"
  elif claude mcp get meta-ads >/dev/null 2>&1; then
    echo "tamam   meta-ads zaten kayıtlı"
  else
    claude mcp add --transport http --scope user meta-ads https://mcp.facebook.com/ads
  fi
  echo "Giriş: Claude Code içinde /mcp > meta-ads"
fi

case ":$PATH:" in *":$HOME/.local/bin:"*) ;; *) echo "Not: ~/.local/bin PATH içinde değil." ;; esac
[ "$KANCA" = 1 ] || echo "Not: yayın kilidi kurulmadı. Kurmak için: ./kurulum.sh --kanca"
