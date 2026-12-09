
from pipeline.portfolio import check_allocation, check_drawdown

# Test 1: Valid allocation (20%)
assert check_allocation(0.20)[0] is True

# Test 2: Excessive allocation (30%)
assert check_allocation(0.30)[0] is False

# Test 3: Negative allocation
assert check_allocation(-0.10)[0] is False

# Test 4: Valid drawdown (5%)
assert check_drawdown(0.05)[0] is True

# Test 5: Excessive drawdown (15%)
assert check_drawdown(0.15)[0] is False

print("ALL PORTFOLIO TESTS PASSED!")
