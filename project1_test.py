from datetime import date
from dateutil.relativedelta import relativedelta


def bondCashFlows(settlementDate, maturityDate, couponRate):
    flow_dates = []

    current = maturityDate
    while current > settlementDate:
        flow_dates.append(current)
        current -= relativedelta(months=6)

    flow_dates.reverse()

    semi_coupon = 100 * couponRate / 2
    flow_amounts = [semi_coupon] * (len(flow_dates) - 1) + [semi_coupon + 100]

    return flow_dates, flow_amounts


def DirtyPrice(settlementDate, maturityDate, couponRate, cleanPrice):
    # Can I assume valid maturity date? Then I don't need gross prev/next functions
    current_coupon = maturityDate
    while current_coupon > settlementDate:
        previous_coupon = current_coupon #ordered so coupon date is stored when loop ends
        current_coupon -= relativedelta(months=6)

    last_coupon = current_coupon
    days_in_period = (previous_coupon - last_coupon).days
    days_accrued = (settlementDate - last_coupon).days
    accrued_interest = 100 * couponRate / 2 * (days_accrued / days_in_period)

    dirty_price = cleanPrice + accrued_interest

    return dirty_price, accrued_interest #rounding?

def test_with_spreadsheet_example():
    settlement, maturity = date(2022, 9, 30), date(2026, 4, 15)
    coupon_rate = 0.0025  # 0.25% (is this an okay format or should I do .25 and skip the *100 later?)
    clean_price = 98.625

    dirty, accrued = DirtyPrice(settlement, maturity, coupon_rate, clean_price)
    print("Dirty Price:", dirty)
    print("Accrued Interest:", accrued)
    print("\n")
    dates, amounts = bondCashFlows(settlement, maturity, coupon_rate)
    print("Future Cash Flows:")
    for d, a in zip(dates, amounts):
        print(f"{d}: {a}")

test_with_spreadsheet_example()