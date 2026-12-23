"""Test the models."""

import json
from datetime import date, timedelta

import pytest
from aresponses import ResponsesMockServer
from syrupy.assertion import SnapshotAssertion

from eiswarnung import Eiswarnung, Forecast

from . import load_fixtures


async def test_forecast_type0(
    aresponses: ResponsesMockServer,
    snapshot: SnapshotAssertion,
    eiswarnung_client: Eiswarnung,
) -> None:
    """Test request for Forecast object."""
    aresponses.add(
        "api.eiswarnung.de",
        "/",
        "GET",
        aresponses.Response(
            text=load_fixtures("forecast_type0.json"),
            status=200,
            headers={"Content-Type": "application/json"},
        ),
    )
    forecast: Forecast = await eiswarnung_client.forecast()
    assert forecast == snapshot
    assert forecast.forecast_type == "No ice"


async def test_forecast_type1(
    aresponses: ResponsesMockServer,
    snapshot: SnapshotAssertion,
    eiswarnung_client: Eiswarnung,
) -> None:
    """Test request for Forecast object."""
    aresponses.add(
        "api.eiswarnung.de",
        "/",
        "GET",
        aresponses.Response(
            text=load_fixtures("forecast_type1.json"),
            status=200,
            headers={"Content-Type": "application/json"},
        ),
    )
    forecast: Forecast = await eiswarnung_client.forecast()
    assert forecast == snapshot
    assert forecast.forecast_type == "Ice"


async def test_forecast_type2(
    aresponses: ResponsesMockServer,
    snapshot: SnapshotAssertion,
    eiswarnung_client: Eiswarnung,
) -> None:
    """Test request for Forecast object."""
    aresponses.add(
        "api.eiswarnung.de",
        "/",
        "GET",
        aresponses.Response(
            text=load_fixtures("forecast_type2.json"),
            status=200,
            headers={"Content-Type": "application/json"},
        ),
    )
    forecast: Forecast = await eiswarnung_client.forecast()
    assert forecast == snapshot
    assert forecast.forecast_type == "Possibly ice"


@pytest.mark.parametrize(
    ("stamp", "hours"), [("2025-01-15 12:00:00", 1), ("2025-07-15 12:00:00", 2)]
)
def test_forecast_local_time(stamp: str, hours: int) -> None:
    """The request follows German local time and the forecast stays a date."""
    data = json.loads(load_fixtures("forecast_type0.json"))
    data["result"]["requestDate"] = stamp
    forecast = Forecast.from_response(data)
    assert forecast.request_date.utcoffset() == timedelta(hours=hours)
    assert forecast.forecast_date == date(2021, 12, 28)
