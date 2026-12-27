import os
import tempfile

import main


def test_line_within_limit():
    assert len(main.LINE) == 136
    assert 1 <= len(main.LINE) <= 280


def test_single_line():
    assert "\n" not in main.LINE
    assert main.LINE.strip() == main.LINE


def test_fridge_complaint():
    low = main.LINE.lower()
    assert "14 dependents" in low
    assert "mystery soup" in low
    assert low.endswith("rent-free since march.")


def test_write_entry():
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
        try:
            path = main.write_entry(main.LINE)
            assert path == os.path.join(tmp, "entry.txt")
            with open(path, encoding="utf-8") as fh:
                assert fh.read() == main.LINE + "\n"
        finally:
            del os.environ["MAKEFUN_OUTPUT_DIR"]


if __name__ == "__main__":
    test_line_within_limit()
    test_single_line()
    test_fridge_complaint()
    test_write_entry()
    print("all tests passed")
