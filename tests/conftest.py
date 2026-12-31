"""Split the suite into balanced shards, for running it across several machines.

``pytest --shard 2/4`` runs the second of four shards. Every test is in exactly one
shard: tests are dealt out, slowest first, each to the shard with the least time so
far, using the times in ``test_durations.json``, measured on Windows; a test with no
recorded time counts as ``DEFAULT_SECONDS``. The deal depends only on the collected
test IDs and that file, so every machine computes the same split. Without
``--shard``, every test runs, as before.
"""

import json
from pathlib import Path
from typing import Final

import pytest

DURATIONS_FILE: Final = Path(__file__).with_name("test_durations.json")

# The typical time of a test not in the durations file, measured on Windows.
DEFAULT_SECONDS: Final = 3.0


@pytest.fixture(autouse=True)
def isolated_environment(
    tmp_path_factory: pytest.TempPathFactory, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Keep the computer's own Git settings and CI's outputs file away from every test.

    A developer's settings, such as signing every commit, would otherwise break the
    tests' commits, and a test of the CI decision run inside CI would write its answers
    into the real step's outputs.
    """
    empty_configuration = tmp_path_factory.mktemp("git") / "empty-config"
    empty_configuration.touch()
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(empty_configuration))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.delenv("GITHUB_OUTPUT", raising=False)


def pytest_addoption(parser: pytest.Parser) -> None:
    """Add the ``--shard`` option, which picks the part of the suite to run.

    Its value is ``INDEX/COUNT``, such as ``2/4`` for the second of four shards, counted
    from 1. pytest calls this hook at startup and stores the value as text;
    ``parse_shard`` checks it once the tests are collected. Without the option the value
    is None, and every test runs.

    Args:
        parser: pytest's option parser.

    """
    parser.addoption(
        "--shard",
        default=None,
        help="Run only shard INDEX/COUNT of the suite, such as 2/4.",
    )


def parse_shard(value: str) -> tuple[int, int]:
    """Read a ``--shard`` value.

    Both parts must be whole numbers in decimal digits, with one ``/`` between them and
    nothing else, not even a space. ``str.isdecimal`` tests that, and not
    ``str.isdigit``, which also accepts characters that ``int`` can't convert, such as
    the superscript in ``²/4``.

    Args:
        value: The option's value, such as ``2/4``.

    Returns:
        The shard's index, counted from 1, and the number of shards.

    Raises:
        pytest.UsageError: If the value isn't INDEX/COUNT with 1 <= INDEX <= COUNT.

    """
    index_text, _, count_text = value.partition("/")
    if not (index_text.isdecimal() and count_text.isdecimal()):
        message = f"--shard must look like 2/4, not {value!r}"
        raise pytest.UsageError(message)

    index, count = int(index_text), int(count_text)
    if not 1 <= index <= count:
        message = f"--shard {value}: the index must be from 1 to {count}"
        raise pytest.UsageError(message)

    return index, count


def assign_shards(
    test_ids: list[str], durations: dict[str, float], count: int
) -> dict[str, int]:
    """Deal tests out to shards so each shard's expected time is about the same.

    Tests are dealt slowest first, ties by test ID, each to the shard with the least
    time so far, ties to the lowest-numbered shard. A test with no recorded time counts
    as ``DEFAULT_SECONDS``.

    Args:
        test_ids: Every collected test ID.
        durations: Measured seconds per test ID.
        count: The number of shards.

    Returns:
        Each test ID's shard, counted from 1.

    """
    totals = [0.0] * count
    shard_of: dict[str, int] = {}
    by_time = sorted(
        test_ids,
        key=lambda test_id: (-durations.get(test_id, DEFAULT_SECONDS), test_id),
    )
    for test_id in by_time:
        lightest = min(range(count), key=lambda shard: (totals[shard], shard))
        shard_of[test_id] = lightest + 1
        totals[lightest] += durations.get(test_id, DEFAULT_SECONDS)

    return shard_of


def pytest_collection_modifyitems(
    config: pytest.Config, items: list[pytest.Item]
) -> None:
    """Keep only the requested shard's tests, deselecting the rest.

    pytest calls this hook once it has collected the tests. ``assign_shards`` deals out
    the whole collection, whichever shard is asked for, so machines that each run one
    shard agree on the split. The tests that stay keep their order, and the others are
    reported to pytest as deselected, so they show in its summary. Without ``--shard``,
    nothing changes.

    Args:
        config: pytest's configuration.
        items: The collected tests, changed in place.

    Raises:
        pytest.UsageError: If the ``--shard`` value is malformed.

    """
    value = config.getoption("--shard")
    if value is None:
        return

    index, count = parse_shard(value)
    durations = json.loads(DURATIONS_FILE.read_text(encoding="utf-8"))
    shard_of = assign_shards([item.nodeid for item in items], durations, count)
    selected = [item for item in items if shard_of[item.nodeid] == index]
    deselected = [item for item in items if shard_of[item.nodeid] != index]
    config.hook.pytest_deselected(items=deselected)

    # Slice assignment changes pytest's own list; "items = selected" would only rebind
    # the local name, and every test would run.
    items[:] = selected
