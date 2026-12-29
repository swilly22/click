from click.formatting import poc_helper


def test_poc_helper():
    assert poc_helper(" a ") == "A"
