import unittest
from feature_tracker import count_completed, mark_complete


class TestFeatureTracker(unittest.TestCase):

    def test_count_completed(self):
        features = [
            {"name": "A", "status": "complete"},
            {"name": "B", "status": "pending"},
        ]

        self.assertEqual(count_completed(features), 1)

    def test_mark_complete(self):
        features = [
            {"name": "A", "status": "pending"},
        ]

        result = mark_complete(features, "A")

        self.assertTrue(result)
        self.assertEqual(features[0]["status"], "complete")

    def test_missing_feature(self):
        features = [
            {"name": "A", "status": "pending"},
        ]

        result = mark_complete(features, "Unknown")

        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()