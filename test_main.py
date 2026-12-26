"""Gate tests for the umbrella excuse entry."""

from main import LINE, check


def test_line_passes_gate():
    check(LINE)


def test_line_is_one_sentence_under_200():
    assert len(LINE) <= 200
    assert LINE.count(".") == 1
    assert "\n" not in LINE


def test_line_has_specific_detail():
    for detail in ("gum", "trunk", "gust", "interview", "drizzles"):
        assert detail in LINE


if __name__ == "__main__":
    test_line_passes_gate()
    test_line_is_one_sentence_under_200()
    test_line_has_specific_detail()
    print(f"all tests passed ({len(LINE)} chars)")
