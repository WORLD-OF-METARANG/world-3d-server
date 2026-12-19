import json, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
class TestWorld3DServerAuditBaseline(unittest.TestCase):
    def test_server_manifest_and_grpc_protos(self):
        pkg = json.loads((ROOT / "server/package.json").read_text(encoding="utf-8"))
        self.assertTrue(bool(pkg))
        self.assertGreaterEqual(len(list((ROOT / "server/protos").rglob("*.proto"))), 1)
if __name__ == "__main__":
    unittest.main()
