""" Tests for answer_call.

DO NOT MODIFY THIS FILE
"""

from answering_machine import answer_call as screener


def test_answerCallForUnknownSameAreaCodeGoodTime():
    result = screener.answer_call("U", True, 9, 0)
    expected = True
    assert result == expected


def test_answerCallForUnknownDifferentAreaCodeGoodTime():
    result = screener.answer_call("U", False, 14, 0)
    expected = False
    assert result == expected


def test_answerCallForUnknownSameAreaCodeBadTime():
    result = screener.answer_call("U", True, 23, 50)
    expected = False
    assert result == expected


def test_answerCallForTelemarketerSameAreaCodeGoodTime():
    result = screener.answer_call("T", True, 10, 40)
    expected = False
    assert result == expected


def test_answerCallForTelemarketerDifferentAreaCodeBadTime():
    result = screener.answer_call("T", False, 23, 0)
    expected = False
    assert result == expected


def test_answerCallForFriendDifferentAreaCodeGoodTime():
    result = screener.answer_call("F", False, 10, 0)
    expected = True
    assert result == expected


def test_answerCallForFriendDifferentAreaCodeBadTime():
    result = screener.answer_call("F", False, 23, 0)
    expected = False
    assert result == expected


def test_answerCallForFriendDifferentAreaCodeGoodTime_2():
    result = screener.answer_call("F", False, 13, 0)
    expected = True
    assert result == expected


def test_answerCallForRelativeDifferentAreaCodeGoodTime():
    result = screener.answer_call("R", False, 9, 0)
    expected = True
    assert result == expected


def test_answerCallForRelativeDifferentAreaCodeBadTime():
    result = screener.answer_call("R", False, 4, 0)
    expected = False
    assert result == expected


def test_answerCallForRelativeDifferentAreaCodeGoodTime_2():
    result = screener.answer_call("R", False, 16, 15)
    expected = True
    assert result == expected


def test_answer_call_for_bad_hour_negative():
    result = screener.answer_call("R", True, -1, 20)
    expected = "Error: hours must be between 0 and 24."
    assert result == expected


def test_answer_call_for_bad_hour_exceeds_max():
    result = screener.answer_call("R", True, 25, 20)
    expected = "Error: hours must be between 0 and 24."
    assert result == expected


def test_answer_call_for_bad_minute_negative():
    result = screener.answer_call("R", True, 12, -1)
    expected = "Error: minute must be between 0 and 59."
    assert result == expected


def test_answer_call_for_bad_minute_exceeds_max():
    result = screener.answer_call("R", True, 15, 60)
    expected = "Error: minute must be between 0 and 59."
    assert result == expected
