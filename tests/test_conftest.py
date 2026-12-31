"""Tests for the ``--shard`` option's value, which ``conftest.py`` reads.

CI splits the suite with that option, so a wrong value must stop the run with a message
that says what the value should look like.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

import conftest


def test_a_shard_value_gives_its_index_and_count() -> None:
    """``2/4`` is the second of four shards.

    This is the control for the refusals below, which a function that refused everything
    would also pass.
    """
    # Arrange: a value as CI passes it, with two different numbers, so that swapping
    # them would show.
    value = "2/4"

    # Act: read it.
    shard = conftest.parse_shard(value)

    # Assert: the index comes first, then the count.
    assert shard == (2, 4)


# A superscript two counts as a digit to str.isdigit, but int can't convert it, in
# either place. The others are ordinary mistakes: no count, and a sign, which int would
# accept.
@pytest.mark.parametrize(
    "value",
    [
        pytest.param("\u00b2/4", id="superscript-index"),
        pytest.param("2/\u00b2", id="superscript-count"),
        pytest.param("2", id="no-count"),
        pytest.param("+2/4", id="sign"),
    ],
)
def test_a_malformed_shard_value_is_refused_with_an_example(value: str) -> None:
    """A value that isn't two whole numbers gets a message with an example.

    pytest prints a ``UsageError`` as one plain line. Any other error, such as the
    ``ValueError`` from ``int``, is shown as an internal error of pytest with a
    traceback, which doesn't say that the option is wrong.
    """
    # Arrange: nothing to add, since the value is the whole input.

    # Act and Assert: a usage error that shows a good value.
    with pytest.raises(pytest.UsageError, match="--shard must look like 2/4, not"):
        conftest.parse_shard(value)
