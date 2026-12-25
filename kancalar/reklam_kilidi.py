#!/usr/bin/env python3
"""Yayın kilidi: Claude Code PreToolUse kancası.

Reklamı yayına alan, para harcatan ya da silen Meta araçlarını durdurur.
Okuma araçları serbesttir. Tanınmayan yazma araçları kullanıcıya sorulur.
Karar verilemeyen durumda araç çalışmaz.
"""
import json
import re
import sys

OKUMA = re.compile(r"^ads_(get_|insights_|library_search$|targeting_search$|budget_estimate$"
                   r"|account_get_|entity_get_report$|entity_schedule_report$|catalog_list_|catalog_get_)")
OLUSTUR = {"ads_create_campaign", "ads_create_ad_set", "ads_create_ad", "ads_create_creative"}
YASAK = {
    "ads_activate_entity": "Yayına alma kullanıcıya ait; Reklam Yöneticisi'nden yapılır.",
    "ads_boost_ig_post": "Gönderi öne çıkarma para harcatır; kullanıcı yapar.",
}


def cozumle(v):
    """JSON metni olarak verilen alanların içine de bakar."""
    if isinstance(v, str) and v.strip()[:1] in "{[" and v.strip():
        try:
            return json.loads(v)
        except ValueError:
            return v
    return v


def alanlar(v):
    v = cozumle(v)
    if isinstance(v, dict):
        for k, d in v.items():
            yield str(k).lower(), d
            yield from alanlar(d)
    elif isinstance(v, list):
        for d in v:
            yield from alanlar(d)


def karar(arac, girdi):
    """(karar, neden) döndürür. karar: None (karışma), 'deny' ya da 'ask'."""
    ad = arac.rsplit("__", 1)[-1]
    if not ad.startswith("ads_"):
        return None, ""
    if ad in YASAK:
        return "deny", YASAK[ad]
    if "delete" in ad:
        return "deny", "Silme geri alınamaz; Reklam Yöneticisi'nden kullanıcı yapar."
    if OKUMA.match(ad):
        return None, ""
    hepsi = list(alanlar(girdi))
    durumlar = [str(d).upper() for k, d in hepsi
                if k in ("status", "configured_status", "effective_status")]
    if any(d != "PAUSED" for d in durumlar):
        return "deny", "Yalnız PAUSED (duraklatılmış) durum kullanılabilir."
    if ad in OLUSTUR:
        return None, ""
    if ad == "ads_update_entity" and any("budget" in k or "bid" in k for k, _ in hepsi):
        return "deny", "Bütçe ve teklif değişikliğini kullanıcı Reklam Yöneticisi'nden yapar."
    return "ask", f"{ad} hesapta değişiklik yapar; kullanıcı onayı gerekir."


def main():
    try:
        veri = json.load(sys.stdin)
        k, neden = karar(veri["tool_name"], veri.get("tool_input") or {})
    except Exception as e:  # kilit bozulursa açık kalmasın
        print(f"Reklam kilidi girdiyi okuyamadı, araç durduruldu: {e}", file=sys.stderr)
        return 2
    if k:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": k,
            "permissionDecisionReason": "Reklam kilidi: " + neden}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
