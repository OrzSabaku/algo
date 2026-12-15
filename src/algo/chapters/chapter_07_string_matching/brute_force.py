import unittest


def search(text: str, pattern: str) -> int | None:
    for i in range(len(text) - len(pattern)):
        if text[i : i + len(pattern)] == pattern:
            return i
    return None


class TestSearchingMethod(unittest.TestCase):
    def test_searching_normal(self):
        text = "Hello"
        pattern = "ll"

        result = search(text, pattern)

        self.assertEqual(result, 2)

    def test_searching_abnormal(self):
        text = "Hello"
        pattern = "omaeyarimasunesugi"

        rslt = search(text, pattern)

        self.assertIsNone(rslt)

    def test_searching_abnormal_edge(self):
        text = ""
        pattern = ""

        rslt = search(text, pattern)

        self.assertIsNone(rslt)


if __name__ == "__main__":
    unittest.main()
