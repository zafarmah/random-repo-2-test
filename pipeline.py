import random

import dagster as dg


@dg.asset
def raw_orders() -> list[dict]:
    return [
        {"id": i, "amount": round(random.uniform(5, 500), 2), "country": random.choice(["DE", "FR", "US"])}
        for i in range(1, 51)
    ]


@dg.asset
def cleaned_orders(raw_orders: list[dict]) -> list[dict]:
    return [o for o in raw_orders if o["amount"] > 0]


@dg.asset
def revenue_by_country(context: dg.AssetExecutionContext, cleaned_orders: list[dict]) -> dict[str, float]:
    totals: dict[str, float] = {}
    for order in cleaned_orders:
        totals[order["country"]] = totals.get(order["country"], 0.0) + order["amount"]
    context.log.info(f"Computed revenue for {len(totals)} countries")
    return totals


@dg.asset_check(asset=revenue_by_country)
def revenue_is_positive(revenue_by_country: dict[str, float]) -> dg.AssetCheckResult:
    return dg.AssetCheckResult(passed=all(v > 0 for v in revenue_by_country.values()))


orders_job = dg.define_asset_job("orders_job", selection=[raw_orders, cleaned_orders, revenue_by_country])

daily_schedule = dg.ScheduleDefinition(job=orders_job, cron_schedule="0 6 * * *")

defs = dg.Definitions(
    assets=[raw_orders, cleaned_orders, revenue_by_country],
    asset_checks=[revenue_is_positive],
    jobs=[orders_job],
    schedules=[daily_schedule],
)
