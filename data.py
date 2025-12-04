from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import pandas as pd
from plot import *

MONTH_TRANSLATIONS: Dict[str, str] = {
    "Ocak": "January",
    "Subat": "February",
    "Mart": "March",
    "Nisan": "April",
    "Mayis": "May",
    "Haziran": "June",
    "Temmuz": "July",
    "Agustos": "August",
    "Eylul": "September",
    "Ekim": "October",
    "Kasim": "November",
    "Aralik": "December",
}

SOURCE_COLUMNS: List[str] = ["Yillar", "Birim", *MONTH_TRANSLATIONS.keys()]
MONTH_LABELS: List[str] = list(MONTH_TRANSLATIONS.values())


def load_data(file_path: str = "data.csv") -> pd.DataFrame:
    """Load the semicolon-separated CSV and normalize column names."""

    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Could not find data file at {path.resolve()}")

    data = pd.read_csv(path, sep=";")

    missing = [column for column in SOURCE_COLUMNS if column not in data.columns]
    if missing:
        raise ValueError(f"CSV file is missing columns: {', '.join(missing)}")

    data = data.rename(
        columns={"Yillar": "Year", "Birim": "Unit", **MONTH_TRANSLATIONS}
    )
    data["Year"] = data["Year"].astype(int)

    for column in MONTH_LABELS:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    ordered_columns = ["Year", "Unit", *MONTH_LABELS]
    return data[ordered_columns]


def get_years(data: pd.DataFrame) -> List[int]:
    """Return the list of available years."""

    return data["Year"].tolist()


def get_month_series(data: pd.DataFrame, year: int) -> List[float]:
    """Return the twelve monthly values for a specific year."""

    row = data.loc[data["Year"] == year]
    if row.empty:
        raise ValueError(f"Year {year} is not present in the dataset.")
    return row.iloc[0][MONTH_LABELS].tolist()


def get_all_months(data: pd.DataFrame) -> List[int]:
    """Return all available months in the dataset."""
    months = []
    for row in range(data.shape[0]):
        for month in MONTH_LABELS:
            months.append(data.loc[row, month])
    print(months)
    return months

def get_yearly_average(data: pd.DataFrame) -> List[float]:
    """Return the average temperature for each year."""

    return data[MONTH_LABELS].mean(axis=1).round(2).tolist()


def get_monthly_average(data: pd.DataFrame) -> List[float]:
    """Average each month across all available years."""

    return data[MONTH_LABELS].mean(axis=0).round(2).tolist()


def get_month_history(data: pd.DataFrame, month: str) -> List[Tuple[int, float]]:
    """Return (year, value) for the requested month across all years."""

    normalized = _normalize_month_label(month)
    series = data[["Year", normalized]].dropna()
    return list(zip(series["Year"].tolist(), series[normalized].tolist()))


def build_plot_payload(
    data: pd.DataFrame, *, year: Optional[int] = None
) -> Dict[str, Any]:
    """Collect the arrays that plot.py expects to consume."""

    target_year = year or int(data["Year"].max())

    return {
        "years": get_years(data),
        "yearly_average": get_yearly_average(data),
        "monthly_average": get_monthly_average(data),
        "year_series": get_month_series(data, target_year),
        "target_year": target_year,
        "all_months": get_all_months(data),
    }


def preview_plots(file_path: str = "data.csv", year: Optional[int] = None) -> None:
    """Load the dataset and hand off the prepared arrays to plot.py."""

    payload = build_plot_payload(load_data(file_path), year=year)

    try:
        from plot import plot_months, plotyears, plotallmothavg
    except ImportError as exc:  # pragma: no cover - import guard
        raise RuntimeError("plot.py must be available to preview plots.") from exc

    plot_months(payload["year_series"])
    plotyears(payload["yearly_average"], payload["years"])
    plotallmothavg(payload["monthly_average"])


def _normalize_month_label(candidate: str) -> str:
    """Map any Turkish or English month label to the canonical English form."""

    lowered = candidate.strip().lower()
    for turkish, english in MONTH_TRANSLATIONS.items():
        if lowered in (turkish.lower(), english.lower()):
            return english
    raise ValueError(f"Unknown month label: {candidate}")


def main() -> None:
    """Display the arrays so they can be piped into plot.py manually."""

    data = load_data()
    payload = build_plot_payload(data)

    print(f"Years: {payload['years']}")
    print(f"Monthly data for {payload['target_year']}: {payload['year_series']}")
    print(f"Yearly averages: {payload['yearly_average']}")
    print(f"Monthly averages: {payload['monthly_average']}")


    plot_months(payload["monthly_average"])
    plotallyears(payload["all_months"])
    plotallyearscontinous(payload["all_months"])






if __name__ == "__main__":
    main()
