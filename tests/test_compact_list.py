from aoc.compact_list import CompactList


def test_add_initial_values() -> None:
    compact_list = CompactList()
    compact_list.append(10, 20)
    assert compact_list[0] == (10, 20)
    assert compact_list.count() == 1


def test_add_independent_values() -> None:
    compact_list = CompactList()
    compact_list.append(10, 20)
    compact_list.append(0, 5)
    compact_list.append(25, 30)
    assert compact_list[0] == (0, 5)
    assert compact_list[1] == (10, 20)
    assert compact_list[2] == (25, 30)
    assert compact_list.count() == 3


def test_add_adjacent_values() -> None:
    compact_list = CompactList()
    compact_list.append(10, 20)
    compact_list.append(0, 9)
    assert compact_list[0] == (0, 20)
    compact_list.append(21, 30)
    assert compact_list[0] == (0, 30)
    assert compact_list.count() == 1


def test_add_different_values() -> None:
    compact_list = CompactList()
    compact_list.append(10, 20)
    compact_list.append(0, 5)
    compact_list.append(30, 40)
    assert compact_list.count() == 3
    compact_list.append(7, 7)
    assert compact_list.count() == 4
    assert compact_list[0] == (0, 5)
    assert compact_list[1] == (7, 7)
    assert compact_list[2] == (10, 20)
    assert compact_list[3] == (30, 40)


def test_add_fully_overlapping_values() -> None:
    compact_list = CompactList()
    compact_list.append(10, 20)
    compact_list.append(9, 21)
    assert compact_list[0] == (9, 21)
    assert compact_list.count() == 1


def test_add_overlapping_values() -> None:
    compact_list = CompactList()
    compact_list.append(10, 20)
    compact_list.append(9, 15)
    compact_list.append(16, 22)
    assert compact_list[0] == (9, 22)
    assert compact_list.count() == 1


def test_add_encompassed_value() -> None:
    compact_list = CompactList()
    compact_list.append(9, 21)
    compact_list.append(10, 20)
    assert compact_list[0] == (9, 21)
    assert compact_list.count() == 1


def test_len() -> None:
    compact_list = CompactList()
    compact_list.append(10, 20)
    assert len(compact_list) == 11
    compact_list.append(-25, -17)
    assert len(compact_list) == 20
