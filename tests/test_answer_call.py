""" Exceeds tests for answer_call.

DO NOT MODIFY THIS FILE
"""

from answering_machine import answer_call as screener


def test_exceeds_exact_7am_allowed():
    result = screener.answer_call("F", False, 7, 0)
    expected = True
    assert result == expected


def test_exceeds_6_59am_blocked():
    result = screener.answer_call("F", False, 6, 59)
    expected = False
    assert result == expected


def test_exceeds_exact_10pm_allowed():
    result = screener.answer_call("R", False, 22, 0)
    expected = True
    assert result == expected


def test_exceeds_10_01pm_blocked():
    result = screener.answer_call("R", False, 22, 1)
    expected = False
    assert result == expected


def test_exceeds_10_30pm_unknown_same_area_blocked():
    result = screener.answer_call("U", True, 22, 30)
    expected = False
    assert result == expected


def test_exceeds_midnight_zero_blocked():
    result = screener.answer_call("F", True, 0, 0)
    expected = False
    assert result == expected


def test_exceeds_midnight_24_blocked():
    result = screener.answer_call("F", True, 24, 0)
    expected = False
    assert result == expected


def test_exceeds_24_with_nonzero_minute_invalid():
    result = screener.answer_call("F", True, 24, 5)
    expected = "Error: hours must be between 0 and 24."
    assert result == expected


def test_exceeds_both_hour_and_minute_invalid_hour_first():
    result = screener.answer_call("U", True, 25, 70)
    expected = "Error: hours must be between 0 and 24."
    assert result == expected


def test_exceeds_both_hour_and_minute_negative_hour_first():
    result = screener.answer_call("U", True, -2, -5)
    expected = "Error: hours must be between 0 and 24."
    assert result == expected


def test_exceeds_lowercase_friend():
    result = screener.answer_call("f", False, 12, 30)
    expected = True
    assert result == expected


def test_exceeds_lowercase_relative():
    result = screener.answer_call("r", False, 18, 0)
    expected = True
    assert result == expected


def test_exceeds_lowercase_unknown_same_area():
    result = screener.answer_call("u", True, 11, 15)
    expected = True
    assert result == expected


def test_exceeds_lowercase_telemarketer():
    result = screener.answer_call("t", True, 11, 15)
    expected = False
    assert result == expected


def test_exceeds_telemarketer_at_exact_boundary_still_blocked():
    result = screener.answer_call("T", True, 7, 0)
    expected = False
    assert result == expected
