"""Check that the Windows shards together ran the whole suite, once, and passed.

The template's Windows checks run as several jobs, each running one shard of the
suite (see ``tests/conftest.py``). A shard that silently ran too few tests would
still pass, so the required check runs this script on what every shard uploaded:
its own unfiltered collection of the suite, and a JUnit report of the tests it
ran. It fails unless:

- every shard's report and collection are present and readable;
- every shard collected the same, non-empty suite;
- every shard ran at least one test, and no test ran in two shards;
- together, the shards ran exactly the collected suite, no more and no less; and
- every test passed, or was skipped for a reason the suite expects on Windows.

Usage::

    python tests/check_shards.py RESULTS_FOLDER --shards 4

where ``RESULTS_FOLDER`` holds one folder per shard, ``windows-shard-1`` and so on,
each with ``collection.txt`` and ``junit.xml``. The exit status is 0 when all is
well, 1 when a rule above is broken, and 2 for a usage error.
"""

import argparse
import xml.etree.ElementTree as ElementTree
from collections import Counter
from collections.abc import Sequence
from pathlib import Path
from typing import Final

# Windows doesn't check out the pinned unwrap-markdown, so its two tests skip there.
EXPECTED_SKIP_REASONS: Final = ("UNWRAP_MARKDOWN doesn't name unwrap_markdown.py",)


def node_id(classname: str, name: str) -> str:
    """Turn a JUnit test case's class name and name into a pytest node ID.

    Only module-level tests are supported: a test in a class would get a wrong ID.

    Args:
        classname: The dotted module path, such as ``tests.test_template``.
        name: The test's name with any parameters, such as ``test_x[code]``.

    Returns:
        The node ID, such as ``tests/test_template.py::test_x[code]``.

    """
    return classname.replace(".", "/") + ".py::" + name


def read_report(report_text: str) -> dict[str, str]:
    """Read each test's outcome from a JUnit report.

    Each ``testcase`` element is one test. One with a ``failure`` or an ``error`` inside
    it failed, one with ``skipped`` was skipped, and any other passed. pytest writes an
    ``error`` when a fixture breaks rather than the test itself, which is no better for
    a check that every test passed.

    Args:
        report_text: The JUnit XML that pytest wrote.

    Returns:
        Each test's node ID and its outcome: ``passed``, ``failed``, or
        ``skipped: `` followed by the skip's reason.

    Raises:
        ValueError: If the report isn't valid XML, or names a test twice.

    """
    try:
        # S314: pytest wrote this report in our own CI run, so it isn't hostile XML.
        root = ElementTree.fromstring(report_text)  # noqa: S314
    except ElementTree.ParseError as parse_error:
        message = f"not a readable JUnit report ({parse_error})"
        raise ValueError(message) from parse_error

    outcomes: dict[str, str] = {}
    for case in root.iter("testcase"):
        test_id = node_id(case.get("classname", ""), case.get("name", ""))
        if test_id in outcomes:
            message = f"names {test_id} twice"
            raise ValueError(message)

        skipped = case.find("skipped")
        if case.find("failure") is not None or case.find("error") is not None:
            outcomes[test_id] = "failed"
        elif skipped is not None:
            outcomes[test_id] = "skipped: " + skipped.get("message", "")
        else:
            outcomes[test_id] = "passed"

    return outcomes


def read_collection(collection_text: str) -> list[str]:
    """Read the node IDs from ``pytest --collect-only -q`` output.

    That output has one node ID on each line, then a blank line and a summary such as
    ``92 tests collected``. Every node ID has a ``::`` between the file and the test,
    and the other lines don't, so that is what tells them apart.

    Args:
        collection_text: The output.

    Returns:
        Every collected node ID, in order.

    """
    return [line.strip() for line in collection_text.splitlines() if "::" in line]


def skip_is_expected(outcome: str) -> bool:
    """Say whether a skipped test skipped for a reason the suite expects.

    Args:
        outcome: The outcome, starting ``skipped: ``.

    Returns:
        True when its reason contains one of ``EXPECTED_SKIP_REASONS``.

    """
    return any(reason in outcome for reason in EXPECTED_SKIP_REASONS)


def shard_problems(
    collections: Sequence[list[str]], reports: Sequence[dict[str, str]]
) -> list[str]:
    """Compare the shards' reports with the suite they collected.

    The module docstring lists what counts as a problem. Shard 1's collection stands for
    the suite, which is safe because every other shard's must be equal to it, in the
    same order. A test that runs in two shards is a problem even when it passes in both:
    each shard works out the split by itself, so an overlap means that they didn't agree
    on it.

    Every rule is checked, so one run shows every problem: first those of the
    collections, then empty shards, repeated tests, missing tests, tests outside the
    suite, and last each test that failed or was skipped for an unexpected reason.

    Args:
        collections: Each shard's full collection, in shard order; at least one.
        reports: Each shard's test outcomes, in shard order.

    Returns:
        Every problem found; none when the shards together ran the whole suite,
        once each, and every test passed or skipped as expected.

    """
    problems: list[str] = []
    suite = collections[0]
    if not suite:
        problems.append("Shard 1 collected no tests.")

    for number, collection in enumerate(collections[1:], start=2):
        if collection != suite:
            problems.append(f"Shard {number} collected a different suite from shard 1.")

    ran = Counter(test_id for report in reports for test_id in report)
    for number, report in enumerate(reports, start=1):
        if not report:
            problems.append(f"Shard {number} ran no tests.")

    problems.extend(
        f"{test_id} ran in {count} shards."
        for test_id, count in ran.items()
        if count > 1
    )
    problems.extend(
        f"{test_id} was collected but ran in no shard."
        for test_id in suite
        if test_id not in ran
    )
    problems.extend(
        f"{test_id} ran but isn't in the collected suite."
        for test_id in ran
        if test_id not in set(suite)
    )
    for report in reports:
        for test_id, outcome in report.items():
            if outcome == "failed":
                problems.append(f"{test_id} failed.")
            elif outcome.startswith("skipped") and not skip_is_expected(outcome):
                problems.append(f"{test_id} skipped unexpectedly ({outcome}).")

    return problems


def main(argument_list: Sequence[str] | None = None) -> int:
    """Check the shards' uploaded results.

    Reads ``collection.txt`` and ``junit.xml`` from the folder of every shard from 1 to
    ``--shards``. That number has to be given, because counting the folders that are
    there would take a cancelled shard for one that never existed. If any file is
    missing or unreadable, each such shard is reported and nothing is compared, since
    that shard's tests would only look as if they never ran.

    Each problem is printed as a line starting with ``::error::``, which GitHub shows on
    the run. Without any, one line says how many tests ran.

    Args:
        argument_list: The arguments, or None to read ``sys.argv``.

    Returns:
        0 when the shards together ran the whole suite and passed, and 1 otherwise.

    Raises:
        SystemExit: If the command line is wrong, or ``--shards`` is below 1, with
            status 2, or ``--help`` was given, with status 0.

    """
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("results", type=Path, help="The folder of shard results.")
    parser.add_argument("--shards", type=int, required=True, help="How many shards.")
    arguments = parser.parse_args(argument_list)
    if arguments.shards < 1:
        parser.error("--shards must be at least 1")

    collections: list[list[str]] = []
    reports: list[dict[str, str]] = []
    problems: list[str] = []
    for number in range(1, arguments.shards + 1):
        folder = arguments.results / f"windows-shard-{number}"
        try:
            collections.append(
                read_collection((folder / "collection.txt").read_text(encoding="utf-8"))
            )
            reports.append(
                read_report((folder / "junit.xml").read_text(encoding="utf-8"))
            )
        except (OSError, ValueError) as read_error:
            problems.append(f"Shard {number}'s results can't be read: {read_error}")

    if not problems:
        problems = shard_problems(collections, reports)

    for problem in problems:
        print(f"::error::{problem}")

    if problems:
        return 1

    tests = sum(len(report) for report in reports)
    print(f"The {arguments.shards} shards ran all {tests} tests once each, and passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
