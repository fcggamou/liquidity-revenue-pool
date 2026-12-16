def test_reserve():
    from revenue_pool.ledger import reserve
    assert reserve([1, 2, -1]) == 2
