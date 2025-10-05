from mypackage import myModule


def test_top_n():
    """make sure top_n works as expected
    """

    assert myModule.top_n([1, 3, 2, 5, 4], 3) == [5, 4, 3], "incorrect"
    assert myModule.top_n([1, 3, 2, 5, 4], 1) == [5], "incorrect"
    assert myModule.top_n([1, 3, 2, 5, 4], 5) == [5, 4, 3, 2, 1], "incorrect"
