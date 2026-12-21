import importlib.util
import pathlib
import unittest

path = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "sync_credly.py"
spec = importlib.util.spec_from_file_location("sync_credly", path)
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)


def badge(id="3e2bf0f1-8101-4d73-a32d-ffc5f3c1aaf6", **overrides):
    base = {"id": id, "public": True, "state": "accepted", "earner_path": "/users/ppsudipta",
            "is_private_badge": False, "issued_at_date": "2026-12-21", "expires_at_date": None,
            "image_url": "https://images.credly.com/images/example/blob",
            "issuer": {"entities": [{"primary": True, "entity": {"name": "Google Cloud"}}]},
            "badge_template": {"name": "Skill badge", "type_category": "Validation", "level": "Foundational"}}
    base.update(overrides)
    return base


def page(data, current=1, pages=1, total=None):
    return {"data": data, "metadata": {"current_page": current, "total_pages": pages,
            "total_count": len(data) if total is None else total}}


class SyncTests(unittest.TestCase):
    def test_public_and_private(self):
        data = [badge(), badge(public=False), badge(is_private_badge=True), badge(state="pending")]
        result = sync.collect(lambda _: page(data))
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["issuer"], "Google Cloud")
        self.assertTrue(result[0]["verification_url"].endswith("/public_url"))

    def test_pagination(self):
        records = [page([badge()], 1, 2, 2),
                   page([badge("ad8a1074-f00b-436e-9c48-845b5af4e26e")], 2, 2, 2)]
        self.assertEqual(len(sync.collect(lambda n: records[n-1])), 2)

    def test_incomplete_or_error(self):
        for bad in ({"data": {"message": "Resource not found."}}, page([badge()], total=2), page([badge(), badge()])):
            with self.assertRaises(ValueError):
                sync.collect(lambda _: bad)

    def test_empty_valid(self):
        self.assertEqual(sync.collect(lambda _: page([])), [])

    def test_html_escape_and_marker_boundaries(self):
        b = sync.normalize(badge(badge_template={"name": "<script> ☁", "type_category": "Learning"}))
        out = sync.replace_region("before\n" + sync.START + "\nold\n" + sync.END + "\nafter", [b])
        self.assertIn("&lt;script&gt;", out)
        self.assertNotIn("<script>", out)
        self.assertTrue(out.startswith("before"))
        self.assertTrue(out.endswith("after"))
        with self.assertRaises(ValueError):
            sync.replace_region("no boundaries", [b])

    def test_unsafe_image_or_owner(self):
        for b in (badge(image_url="https://example.com/x"), badge(earner_path="/users/someone-else")):
            with self.assertRaises(ValueError):
                sync.normalize(b)


if __name__ == "__main__":
    unittest.main()
