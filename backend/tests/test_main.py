import sys
import os
import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import pandas as pd
import numpy as np

# Add the backend directory to sys.path so we can import from main
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from main import app

client = TestClient(app)

def test_get_metrics_success():
    """
    Test the /api/metrics endpoint with mocked yfinance data.
    """
    # Create a mock DataFrame structure mimicking yfinance output
    tickers = ["AAPL", "MSFT"]

    # 10 days of data
    dates = pd.date_range(start="2023-01-01", periods=10)

    # AAPL data: increasing price (150 to 159)
    # Day 8 (index -2): 158.0
    # Day 9 (index -1): 159.0
    aapl_close = [150.0 + i for i in range(10)]

    # MSFT data: decreasing price (300 to 291)
    # Day 8: 292.0
    # Day 9: 291.0
    msft_close = [300.0 - i for i in range(10)]

    data = {}
    for ticker, close_data in zip(tickers, [aapl_close, msft_close]):
        # yfinance returns multiple columns usually, but code only uses Close
        data[(ticker, "Close")] = close_data

    # Create the DataFrame
    mock_df = pd.DataFrame(data, index=dates)
    mock_df.columns = pd.MultiIndex.from_tuples(mock_df.columns)

    # Patch TOP_10_MAP and yfinance.download
    # We patch TOP_10_MAP to ensure the loop in get_metrics iterates over our test tickers
    mock_top_10 = {t: f"{t.lower()}.com" for t in tickers}

    with patch("main.TOP_10_MAP", mock_top_10):
        with patch("yfinance.download", return_value=mock_df):
            response = client.get("/api/metrics")

            assert response.status_code == 200
            json_data = response.json()

            assert len(json_data) == 2

            # Verify AAPL (Increasing)
            aapl = next(item for item in json_data if item["symbol"] == "AAPL")
            assert aapl["name"] == "AAPL"
            assert aapl["revenue"] == "159.00"
            assert aapl["changeValue"] == "1.00"

            # Expected %: (1.0 / 158.0) * 100
            expected_pct = (1.0 / 158.0) * 100
            assert aapl["changePercent"] == f"{expected_pct:.2f}"

            assert aapl["isPositive"] is True
            assert len(aapl["history"]) == 10
            assert aapl["history"][-1] == 159.0

            # Verify MSFT (Decreasing)
            msft = next(item for item in json_data if item["symbol"] == "MSFT")
            assert msft["name"] == "MSFT"
            assert msft["revenue"] == "291.00"
            assert msft["changeValue"] == "1.00" # Absolute value

            # Expected %: (-1.0 / 292.0) * 100
            expected_pct_msft = (-1.0 / 292.0) * 100
            assert msft["changePercent"] == f"{expected_pct_msft:.2f}"

            assert msft["isPositive"] is False

def test_get_metrics_empty_data():
    """
    Test handling when yfinance returns empty data.
    """
    # Case 1: yfinance returns empty DataFrame
    with patch("main.TOP_10_MAP", {"AAPL": "apple.com"}):
        with patch("yfinance.download", return_value=pd.DataFrame()):
             response = client.get("/api/metrics")
             assert response.status_code == 200
             assert response.json() == []

def test_get_metrics_insufficient_data():
    """
    Test handling when a ticker has less than 2 data points.
    """
    dates = pd.date_range(start="2023-01-01", periods=1)
    data = {("AAPL", "Close"): [150.0]}
    mock_df = pd.DataFrame(data, index=dates)
    mock_df.columns = pd.MultiIndex.from_tuples(mock_df.columns)

    with patch("main.TOP_10_MAP", {"AAPL": "apple.com"}):
        with patch("yfinance.download", return_value=mock_df):
             response = client.get("/api/metrics")
             assert response.status_code == 200
             assert response.json() == []

def test_get_metrics_partial_failure():
    """
    Test that the endpoint survives a missing ticker in the data.
    """
    tickers = ["AAPL", "MSFT"]
    dates = pd.date_range(start="2023-01-01", periods=10)

    # AAPL has data
    aapl_close = [150.0 + i for i in range(10)]

    data = {}
    data[("AAPL", "Close")] = aapl_close
    # MSFT is missing

    mock_df = pd.DataFrame(data, index=dates)
    mock_df.columns = pd.MultiIndex.from_tuples(mock_df.columns)

    mock_top_10 = {t: f"{t.lower()}.com" for t in tickers}

    with patch("main.TOP_10_MAP", mock_top_10):
        with patch("yfinance.download", return_value=mock_df):
            response = client.get("/api/metrics")
            assert response.status_code == 200
            json_data = response.json()

            # Should have AAPL, but MSFT skipped
            assert len(json_data) == 1
            assert json_data[0]["symbol"] == "AAPL"
