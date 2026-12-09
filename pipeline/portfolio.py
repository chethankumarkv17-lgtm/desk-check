
MAX_STOCK_ALLOCATION = 0.25
MAX_PORTFOLIO_DRAWDOWN = 0.10


def check_allocation(allocation: float) -> tuple[bool, str]:
    """
    Check whether a stock allocation is within the 25% limit.
    Allocation should be a decimal (example: 0.20 = 20%).
    """

    if allocation < 0:
        return False, "Allocation cannot be negative."

    if allocation > 1:
        return False, "Allocation cannot exceed 100%."

    if allocation > MAX_STOCK_ALLOCATION:
        return False, "Rejected: stock allocation exceeds 25%."

    return True, "Allocation accepted."


def check_drawdown(drawdown: float) -> tuple[bool, str]:
    """
    Check whether portfolio drawdown exceeds the 10% limit.
    Drawdown should be a decimal (example: 0.05 = 5%).
    """

    if drawdown < 0:
        return False, "Drawdown cannot be negative."

    if drawdown > 1:
        return False, "Drawdown cannot exceed 100%."

    if drawdown > MAX_PORTFOLIO_DRAWDOWN:
        return False, "Warning: portfolio drawdown exceeds 10%."

    return True, "Drawdown within the configured limit."
