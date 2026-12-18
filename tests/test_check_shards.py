"""Tests for the check that the Windows shards ran the whole suite."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

import check_shards

SUITE = [
    "tests/test_template.py::test_a",
    "tests/test_template.py::test_b[code]",
    "tests/test_template.py::test_c",
    "tests/test_template.py::test_unwrap",
]
UNWRAP_SKIP = (
    "skipped: tests\\test_template.py:293: "
    "UNWRAP_MARKDOWN doesn't name unwrap_markdown.py"
)


def junit(cases: dict[str, str]) -> str:
    """Write a JUnit report like pytest's for the given outcomes.

    Args:
        cases: Each node ID and its outcome: ``passed``, ``failed``, or
            ``skipped: `` and a reason.

    Returns:
        The report's XML.

    """
    lines = ['<?xml version="1.0" encoding="utf-8"?><testsuites><testsuite>']
    for test_id, outcome in cases.items():
        module, _, name = test_id.partition(".py::")
        classname = module.replace("/", ".")
        if outcome == "failed":
            body = '<failure message="boom"/>'
        elif outcome.startswith("skipped"):
            reason = outcome.removeprefix("skipped: ")
            body = f'<skipped type="pytest.skip" message="{reason}"/>'
        else:
            body = ""
        lines.append(
            f'<testcase classname="{classname}" name="{name}">{body}</testcase>'
        )
    lines.append("</testsuite></testsuites>")
    return "".join(lines)


def write_results(
    folder: Path, shards: list[dict[str, str]], collection: list[str] = SUITE
) -> None:
    """Write each shard's results as the Windows jobs upload them.

    Args:
        folder: Where to write ``windows-shard-1`` and so on.
        shards: Each shard's outcomes.
        collection: The suite every shard collected.

    """
    for number, cases in enumerate(shards, start=1):
        shard_folder = folder / f"windows-shard-{number}"
        shard_folder.mkdir(parents=True)
        (shard_folder / "collection.txt").write_text(
            "\n".join(collection) + "\n\n4 tests collected\n", encoding="utf-8"
        )
        (shard_folder / "junit.xml").write_text(junit(cases), encoding="utf-8")


def test_shards_that_ran_the_whole_suite_once_pass(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Two shards that between them ran every test once, all passing, pass.

    The unwrap test's skip is the one the suite expects on Windows, so it counts.
    """
    # Arrange: the suite split over two shards, each test once.
    write_results(
        tmp_path,
        [
            {SUITE[0]: "passed", SUITE[3]: UNWRAP_SKIP},
            {SUITE[1]: "passed", SUITE[2]: "passed"},
        ],
    )

    # Act: check the results.
    status = check_shards.main([str(tmp_path), "--shards", "2"])

    # Assert: it passes and says how many tests ran.
    assert status == 0
    assert "ran all 4 tests once each" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("shards", "expected_problem"),
    [
        pytest.param(
            [{SUITE[0]: "passed", SUITE[3]: UNWRAP_SKIP}, {SUITE[1]: "passed"}],
            "test_c was collected but ran in no shard",
            id="a-test-ran-nowhere",
        ),
        pytest.param(
            [
                {SUITE[0]: "passed", SUITE[3]: UNWRAP_SKIP, SUITE[1]: "passed"},
                {SUITE[1]: "passed", SUITE[2]: "passed"},
            ],
            "test_b[code] ran in 2 shards",
            id="a-test-ran-twice",
        ),
        pytest.param(
            [
                {SUITE[0]: "passed", SUITE[3]: UNWRAP_SKIP},
                {SUITE[1]: "failed", SUITE[2]: "passed"},
            ],
            "test_b[code] failed",
            id="a-test-failed",
        ),
        pytest.param(
            [
                {SUITE[0]: "skipped: no reason given", SUITE[3]: UNWRAP_SKIP},
                {SUITE[1]: "passed", SUITE[2]: "passed"},
            ],
            "test_a skipped unexpectedly",
            id="an-unexpected-skip",
        ),
        pytest.param(
            [{**dict.fromkeys(SUITE[:3], "passed"), SUITE[3]: UNWRAP_SKIP}, {}],
            "Shard 2 ran no tests",
            id="an-empty-shard",
        ),
        pytest.param(
            [
                {SUITE[0]: "passed", SUITE[3]: UNWRAP_SKIP},
                {
                    SUITE[1]: "passed",
                    SUITE[2]: "passed",
                    "tests/other.py::test_x": "passed",
                },
            ],
            "tests/other.py::test_x ran but isn't in the collected suite",
            id="a-test-outside-the-suite",
        ),
    ],
)
def test_shards_that_missed_repeated_or_failed_a_test_fail(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    shards: list[dict[str, str]],
    expected_problem: str,
) -> None:
    """Any gap, overlap, failure, unexpected skip, or empty shard fails the check.

    A shard job passes when its own tests pass, so without this check a split that
    dropped a test, or ran one twice and another never, would still go green.
    """
    # Arrange: two shards' results with the problem.
    write_results(tmp_path, shards)

    # Act: check the results.
    status = check_shards.main([str(tmp_path), "--shards", "2"])

    # Assert: it fails, naming the problem.
    assert status == 1
    assert expected_problem in capsys.readouterr().out


def test_shards_that_collected_different_suites_fail(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Every shard must collect the same suite, or the comparison means nothing."""
    # Arrange: two shards that ran the suite between them, but where the second
    # collected one test fewer.
    write_results(
        tmp_path,
        [
            {SUITE[0]: "passed", SUITE[3]: UNWRAP_SKIP},
            {SUITE[1]: "passed", SUITE[2]: "passed"},
        ],
    )
    (tmp_path / "windows-shard-2" / "collection.txt").write_text(
        "\n".join(SUITE[:3]) + "\n", encoding="utf-8"
    )

    # Act: check the results.
    status = check_shards.main([str(tmp_path), "--shards", "2"])

    # Assert: it fails, naming the shard that differs.
    assert status == 1
    assert "Shard 2 collected a different suite" in capsys.readouterr().out


def test_a_missing_shard_fails(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """A shard whose results never arrived, such as a cancelled job, fails the check."""
    # Arrange: results for two shards, when four were expected.
    write_results(
        tmp_path,
        [
            {SUITE[0]: "passed", SUITE[3]: UNWRAP_SKIP},
            {SUITE[1]: "passed", SUITE[2]: "passed"},
        ],
    )

    # Act: check for four shards.
    status = check_shards.main([str(tmp_path), "--shards", "4"])

    # Assert: it fails, naming the missing shards.
    assert status == 1
    output = capsys.readouterr().out
    assert "Shard 3's results can't be read" in output
    assert "Shard 4's results can't be read" in output
