import unittest

from mini_word_wrap import wrap, wrap_lines


class WrapLinesTests(unittest.TestCase):
    def test_wraps_simple_sentence(self):
        self.assertEqual(
            wrap_lines("the quick brown fox jumps", 10),
            ["the quick", "brown fox", "jumps"],
        )

    def test_preserves_indentation_on_continuation_lines(self):
        self.assertEqual(
            wrap_lines("    alpha beta gamma delta", 12),
            ["    alpha", "    beta", "    gamma", "    delta"],
        )

    def test_blank_line_becomes_empty_string(self):
        self.assertEqual(wrap_lines("a b\n\nc d", 5), ["a b", "", "c d"])

    def test_line_with_only_whitespace_keeps_that_whitespace(self):
        self.assertEqual(wrap_lines("a\n   \nb", 5), ["a", "   ", "b"])

    def test_word_longer_than_width_is_not_split(self):
        self.assertEqual(
            wrap_lines("hi supercalifragilistic ok", 8),
            ["hi", "supercalifragilistic", "ok"],
        )

    def test_indent_wider_than_width_still_emits_words(self):
        # The indent counts toward the width, but we never drop content.
        self.assertEqual(
            wrap_lines("        a b", 4),
            ["        a", "        b"],
        )

    def test_tab_width_affects_indent_measurement(self):
        # One tab counts as 4 columns here, leaving 4 for content in width 8.
        self.assertEqual(
            wrap_lines("\tfoo bar", 8, tab_width=4),
            ["\tfoo", "\tbar"],
        )

    def test_multiple_lines_each_keep_their_own_indent(self):
        self.assertEqual(
            wrap_lines("  one two three\n\tfour five", 10),
            ["  one two", "  three", "\tfour", "\tfive"],
        )

    def test_rejects_non_positive_width(self):
        with self.assertRaises(ValueError):
            wrap_lines("x", 0)

    def test_rejects_non_positive_tab_width(self):
        with self.assertRaises(ValueError):
            wrap_lines("x", 5, tab_width=0)


class WrapTests(unittest.TestCase):
    def test_join_with_newlines(self):
        self.assertEqual(wrap("  a b c", 4), "  a\n  b\n  c")

    def test_empty_input_round_trips(self):
        self.assertEqual(wrap("", 10), "")


if __name__ == "__main__":
    unittest.main()
