import json
import subprocess
import sys
import unittest
from pathlib import Path

KILIT = Path(__file__).resolve().parent.parent / "kancalar/reklam_kilidi.py"


def sor(arac, girdi=None, ham=None):
    """Kilidi Claude Code'un çağırdığı gibi, stdin üzerinden çalıştırır."""
    veri = ham if ham is not None else json.dumps({"tool_name": "mcp__meta-ads__" + arac, "tool_input": girdi or {}})
    p = subprocess.run([sys.executable, "-B", str(KILIT)], input=veri, capture_output=True, text=True)
    if p.returncode:
        return p.returncode
    return json.loads(p.stdout)["hookSpecificOutput"]["permissionDecision"] if p.stdout else None


class Kilit(unittest.TestCase):
    def test_kararlar(self):
        for arac, girdi, beklenen in [
            ("ads_library_search", {"ad_active_status": "ACTIVE"}, None),
            ("ads_get_ad_entities", {"filters": [{"status": "ACTIVE"}]}, None),
            ("ads_activate_entity", {"id": "1"}, "deny"),
            ("ads_boost_ig_post", {}, "deny"),
            ("ads_delete_entity", {}, "deny"),
            ("ads_catalog_delete_product", {}, "deny"),
            ("ads_create_campaign", {"status": "PAUSED", "daily_budget": 100}, None),
            ("ads_create_campaign", {"status": "ACTIVE"}, "deny"),
            ("ads_create_ad", {"spec": "{\"status\": \"active\"}"}, "deny"),
            ("ads_create_ad_set", {"a": [{"b": {"configured_status": "ACTIVE"}}]}, "deny"),
            ("ads_update_entity", {"daily_budget": 5}, "deny"),
            ("ads_update_entity", {"fields": "{\"bid_amount\": 5}"}, "deny"),
            ("ads_update_entity", {"status": "ACTIVE"}, "deny"),
            ("ads_update_entity", {"name": "x"}, "ask"),
            ("ads_yeni_bilinmeyen", {}, "ask"),
        ]:
            with self.subTest(arac=arac, girdi=girdi):
                self.assertEqual(sor(arac, girdi), beklenen)

    def test_bozuk_girdi_durdurur(self):
        for ham in ("", "{", "[]", "{}"):
            self.assertEqual(sor("", ham=ham), 2)

    def test_baska_araca_karismaz(self):
        self.assertIsNone(sor("", ham='{"tool_name":"Bash","tool_input":{"status":"ACTIVE"}}'))


if __name__ == "__main__":
    unittest.main()
