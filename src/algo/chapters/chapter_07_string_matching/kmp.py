#  処理の図示
#  notes/chapters/chapter_07_string_matching/kmp.svg


import unittest

border = [0, 0, 0, 1, 2, 3, 3, 0]


def search(text: str, pattern: str) -> int | None:
    i = 0
    j = 0

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1

            if j == len(pattern):
                return i - len(pattern)
        elif j == 0:
            i += 1
        else:
            j = border[j]

    return None


class TestSearchingMethod(unittest.TestCase):
    def test_normal(self):
        text = "ABABABC"
        pattern = "ABC"

        result = search(text, pattern)

        self.assertEqual(result, 4)


if __name__ == "__main__":
    unittest.main()
