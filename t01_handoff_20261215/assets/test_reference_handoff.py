import copy

import numpy as np
import pytest

from reference_handoff import check_handoff


def reference(rows=130):
    result = {key: np.zeros((rows, width), np.float32)
              for key, width in (("thing", 7), ("wrist", 7), ("fingers", 20))}
    result["thing"][:, 3] = result["wrist"][:, 3] = 1
    result["has_interaction"] = np.ones(rows, bool)
    return result


def test_next_target_plus_forty_is_protected():
    before, after = reference(), reference()
    after["thing"][114:, 0] = .001
    got = check_handoff(before, after, target_cursor=73)
    assert got["protected_through_row"] == 113
    assert got["first_mutable_row"] == 114
    after["thing"][113, 0] = .001
    with pytest.raises(ValueError, match="row 113"):
        check_handoff(before, after, target_cursor=73)


@pytest.mark.parametrize("field", ["thing", "wrist", "fingers", "has_interaction"])
def test_all_supplied_reference_channels_and_history_are_protected(field):
    before, after = reference(), reference()
    if field == "has_interaction":
        after[field][12] = False
    else:
        after[field][12, 0] = 1
    with pytest.raises(ValueError, match="row 12"):
        check_handoff(before, after, target_cursor=73)


def test_lengthening_a_clip_cannot_claim_identical_future_valid_flags():
    with pytest.raises(ValueError, match="horizon"):
        check_handoff(reference(90), reference(130), target_cursor=73)


def test_suffix_length_may_change_after_protected_horizon():
    got = check_handoff(reference(130), reference(900), target_cursor=73)
    assert got["protected_through_row"] == 113


@pytest.mark.parametrize("value", [-1, .5, True])
def test_invalid_cursor(value):
    with pytest.raises(ValueError, match="nonnegative integer"):
        check_handoff(reference(), reference(), target_cursor=value)


def test_nonfinite_or_changed_schema_refused():
    before, after = reference(), reference()
    after["thing"][60, 0] = np.nan
    with pytest.raises(ValueError, match="nonfinite"):
        check_handoff(before, after, target_cursor=73)
    after = reference()
    del after["has_interaction"]
    with pytest.raises(ValueError, match="matching has_interaction"):
        check_handoff(before, after, target_cursor=73)


def test_no_mutation_or_controller_calls():
    before, after = reference(), reference()
    saved = copy.deepcopy((before, after))
    check_handoff(before, after, target_cursor=73)
    for actual, expected in zip((before, after), saved):
        for key in expected:
            assert np.array_equal(actual[key], expected[key])
