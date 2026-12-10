"""Extracción de un día de precios de carburantes desde la API."""

from datetime import date
from typing import Any

from carburantes.constants import MIN_STATIONS
from carburantes.errors import InvalidResponseError


def validate_response(data: dict[str, Any], day: date, min_stations: int = MIN_STATIONS) -> None:
    """
    Verifica que la respuesta de la API esté completa y sea del día pedido.

    Es una función pura: no usa red ni disco, así que se testea con diccionarios
    armados a mano.

    Args:
        data: JSON de la respuesta del endpoint histórico, ya parseado.
        day: Día que se pidió.
        min_stations: Cantidad mínima de estaciones para considerar la respuesta completa.

    Raises:
        InvalidResponseError: Si falla alguna regla. El mensaje dice cuál.
    """
    result = data.get("ResultadoConsulta")
    if result != "OK":
        raise InvalidResponseError(f"ResultadoConsulta is not OK: {result!r}")

    stations = data.get("ListaEESSPrecio")
    if not isinstance(stations, list):
        raise InvalidResponseError("ListaEESSPrecio is missing or is not a list")

    if len(stations) < min_stations:
        raise InvalidResponseError(
            f"Too few stations: got {len(stations)}, expected at least {min_stations}"
        )

    # "Fecha" viene como "01/12/2026 0:00:00": solo importa la parte de la fecha.
    response_day = str(data.get("Fecha") or "").split(" ")[0]
    expected_day = day.strftime("%d/%m/%Y")
    if response_day != expected_day:
        raise InvalidResponseError(
            f"Response date {response_day!r} does not match requested date {expected_day!r}"
        )

    ids = [station.get("IDEESS") for station in stations]
    if len(ids) != len(set(ids)):
        raise InvalidResponseError(f"Duplicated IDEESS: {len(ids) - len(set(ids))} repeated")
