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

import pytest

DURATIONS_FILE = Path(__file__).with_name("test_durations.json")
# The typical time of a test not in the durations file, measured on Windows.
DEFAULT_SECONDS = 3.0


def pytest_addoption(parser: pytest.Parser) -> None:
    """Add the ``--shard`` option.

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

    Args:
        value: The option's value, such as ``2/4``.

    Returns:
        The shard's index, counted from 1, and the number of shards.

    Raises:
        pytest.UsageError: If the value isn't INDEX/COUNT with 1 <= INDEX <= COUNT.

    """
    index_text, _, count_text = value.partition("/")
    if not (index_text.isdigit() and count_text.isdigit()):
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

    Args:
        config: pytest's configuration.
        items: The collected tests, changed in place.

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
    items[:] = selected
