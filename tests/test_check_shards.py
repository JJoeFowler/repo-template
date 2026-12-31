"""Tests for the check that the Windows shards ran the whole suite.

A shard that ran too few tests still passes, so this check is what notices.
"""

import sys
from pathlib import Path
from typing import Final

import pytest

sys.path.insert(0, str(Path(__file__).parent))

import check_shards

# A small suite: plain tests, one with a parameter, and the one that skips on Windows.
SUITE: Final = [
    "tests/test_template.py::test_a",
    "tests/test_template.py::test_b[code]",
    "tests/test_template.py::test_c",
    "tests/test_template.py::test_unwrap",
]

# The skip as pytest reports it on Windows, with the file, the line, and the reason.
UNWRAP_SKIP: Final = (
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


def write_results(folder: Path, shards: list[dict[str, str]]) -> None:
    """Write each shard's results as the Windows jobs upload them.

    Every shard's collection is the whole of ``SUITE``.

    Args:
        folder: Where to write ``windows-shard-1`` and so on.
        shards: Each shard's outcomes.

    """
    for number, cases in enumerate(shards, start=1):
        shard_folder = folder / f"windows-shard-{number}"
        shard_folder.mkdir(parents=True)
        (shard_folder / "collection.txt").write_text(
            "\n".join(SUITE) + "\n\n4 tests collected\n", encoding="utf-8"
        )
        (shard_folder / "junit.xml").write_text(junit(cases), encoding="utf-8")


def test_shards_that_ran_the_whole_suite_once_pass(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Two shards that between them ran every test once, all passing, pass.

    This is the control for the failures below: a check that refused everything would
    pass all of those tests, and would keep every pull request from being merged. The
    unwrap test's skip is the one the suite expects on Windows, so it counts as run.
    """
    # Arrange: the four tests split over two shards, each once, with the one skip that
    # Windows is expected to have. Nothing here gives a reason to fail.
    write_results(
        tmp_path,
        [
            {SUITE[0]: "passed", SUITE[3]: UNWRAP_SKIP},
            {SUITE[1]: "passed", SUITE[2]: "passed"},
        ],
    )

    # Act: run the check as CI does, on a folder of results, telling it how many shards
    # to expect.
    status = check_shards.main([str(tmp_path), "--shards", "2"])

    # Assert: it passes and gives the number of tests. The number shows that the results
    # were really read, since a check that finds nothing could also end well.
    assert status == 0
    assert "ran all 4 tests once each" in capsys.readouterr().out


# Each way that a green set of shards can hide something: a test that ran nowhere, one
# that ran twice, one that failed, a skip nobody expected, a shard with no tests, and a
# test that isn't in the suite.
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
    # Arrange: the results of two shards with this case's one problem, and everything
    # else as in the good run above.
    write_results(tmp_path, shards)

    # Act: run the check in the same way as for the good run, so that the results are
    # the only difference.
    status = check_shards.main([str(tmp_path), "--shards", "2"])

    # Assert: it fails and names the test or the shard. A person has to know which one,
    # and the name also shows that it failed for this reason.
    assert status == 1
    assert expected_problem in capsys.readouterr().out


def test_shards_that_collected_different_suites_fail(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Every shard must collect the same suite, or the comparison means nothing.

    Each shard runs its share of the list it collected. If the lists differ, a test can
    fall between the shares without any shard noticing.
    """
    # Arrange: the good run again, except that the second shard collected one test
    # fewer. Every test still ran once, so only the lists can give it away.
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

    # Act: run the check in the same way as for the good run.
    status = check_shards.main([str(tmp_path), "--shards", "2"])

    # Assert: it fails and names the shard that differs. A check that trusts the first
    # shard's list would pass.
    assert status == 1
    assert "Shard 2 collected a different suite" in capsys.readouterr().out


def test_a_missing_shard_fails(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """A shard whose results never arrived, such as a cancelled job, fails the check.

    Counting only the results that arrived would take a cancelled job for one with
    nothing to report.
    """
    # Arrange: two good shards that between them ran the whole suite, so what is there
    # gives no reason to fail.
    write_results(
        tmp_path,
        [
            {SUITE[0]: "passed", SUITE[3]: UNWRAP_SKIP},
            {SUITE[1]: "passed", SUITE[2]: "passed"},
        ],
    )

    # Act: run the check, telling it to expect four, which is how CI knows that some are
    # missing.
    status = check_shards.main([str(tmp_path), "--shards", "4"])

    # Assert: it fails and names both missing shards. Stopping at the first would hide
    # the second.
    assert status == 1
    output = capsys.readouterr().out
    assert "Shard 3's results can't be read" in output
    assert "Shard 4's results can't be read" in output


def test_a_shard_count_below_one_is_a_usage_error(tmp_path: Path) -> None:
    """Expecting no shards is refused, since there would be nothing to compare.

    It's most likely an empty or wrong value in the workflow, and a check of nothing
    must not pass.
    """
    # Arrange: nothing to add, since the count is refused before any file is read.

    # Act and Assert: the script stops with status 2, argparse's status for a command
    # line it can't use, so it isn't mistaken for a failed shard.
    with pytest.raises(SystemExit) as exit_information:
        check_shards.main([str(tmp_path), "--shards", "0"])

    assert exit_information.value.code == 2
