"""
Tests for reports API endpoints (quarterly and monthly trends).
"""
import pytest


class TestReportsEndpoints:
    """Test suite for /api/reports/* endpoints."""

    def test_get_quarterly_reports(self, client):
        """Test getting quarterly reports without filters."""
        response = client.get("/api/reports/quarterly")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

        for quarter in data:
            assert quarter["quarter"].startswith("Q")
            assert isinstance(quarter["total_orders"], int)
            assert isinstance(quarter["total_revenue"], (int, float))
            assert isinstance(quarter["avg_order_value"], (int, float))
            assert 0 <= quarter["fulfillment_rate"] <= 100

    def test_quarterly_reports_sorted(self, client):
        """Test that quarters are returned in order."""
        data = client.get("/api/reports/quarterly").json()
        quarters = [q["quarter"] for q in data]
        assert quarters == sorted(quarters)

    def test_quarterly_matches_orders(self, client):
        """Test that quarterly totals add up to the orders endpoint."""
        orders = client.get("/api/orders").json()
        quarters = client.get("/api/reports/quarterly").json()

        assert sum(q["total_orders"] for q in quarters) == len(orders)
        expected_revenue = sum(o["total_value"] for o in orders)
        assert abs(sum(q["total_revenue"] for q in quarters) - expected_revenue) < 0.05

    def test_get_monthly_trends(self, client):
        """Test getting monthly trends without filters."""
        response = client.get("/api/reports/monthly-trends")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

        for month in data:
            assert len(month["month"]) == 7  # YYYY-MM
            assert isinstance(month["order_count"], int)
            assert isinstance(month["revenue"], (int, float))

        months = [m["month"] for m in data]
        assert months == sorted(months)

    def test_monthly_trends_match_orders(self, client):
        """Test that monthly order counts add up to the orders endpoint."""
        orders = client.get("/api/orders").json()
        months = client.get("/api/reports/monthly-trends").json()
        assert sum(m["order_count"] for m in months) == len(orders)

    @pytest.mark.parametrize("endpoint", ["quarterly", "monthly-trends"])
    def test_reports_filter_by_warehouse(self, client, endpoint):
        """Test that the warehouse filter changes the totals like /api/orders does."""
        orders = client.get("/api/orders?warehouse=Tokyo").json()
        data = client.get(f"/api/reports/{endpoint}?warehouse=Tokyo").json()

        key = "total_orders" if endpoint == "quarterly" else "order_count"
        assert sum(row[key] for row in data) == len(orders)

    @pytest.mark.parametrize("endpoint", ["quarterly", "monthly-trends"])
    def test_reports_multiple_filters(self, client, endpoint):
        """Test combining warehouse, category and status filters."""
        query = "warehouse=San Francisco&category=Sensors&status=Delivered"
        orders = client.get(f"/api/orders?{query}").json()
        data = client.get(f"/api/reports/{endpoint}?{query}").json()

        key = "total_orders" if endpoint == "quarterly" else "order_count"
        assert sum(row[key] for row in data) == len(orders)

    def test_quarterly_filter_by_month(self, client):
        """Test that a single-month filter leaves only that month's quarter."""
        data = client.get("/api/reports/quarterly?month=2025-02").json()
        assert [q["quarter"] for q in data] == ["Q1-2025"]

    def test_monthly_filter_by_quarter(self, client):
        """Test that a quarter filter leaves only that quarter's months."""
        data = client.get("/api/reports/monthly-trends?month=Q2-2025").json()
        assert len(data) > 0
        assert all(m["month"] in ("2025-04", "2025-05", "2025-06") for m in data)

    def test_status_filter_gives_full_fulfillment(self, client):
        """Test that filtering on Delivered yields a 100% fulfillment rate."""
        data = client.get("/api/reports/quarterly?status=Delivered").json()
        assert len(data) > 0
        assert all(q["fulfillment_rate"] == 100 for q in data)

    @pytest.mark.parametrize("endpoint", ["quarterly", "monthly-trends"])
    def test_reports_no_matching_orders(self, client, endpoint):
        """Test that filters matching nothing return an empty list, not an error."""
        response = client.get(f"/api/reports/{endpoint}?warehouse=Nowhere")
        assert response.status_code == 200
        assert response.json() == []

    @pytest.mark.parametrize("endpoint", ["quarterly", "monthly-trends"])
    def test_reports_all_values_ignored(self, client, endpoint):
        """Test that 'all' behaves like no filter."""
        unfiltered = client.get(f"/api/reports/{endpoint}").json()
        filtered = client.get(
            f"/api/reports/{endpoint}?warehouse=all&category=all&status=all&month=all"
        ).json()
        assert filtered == unfiltered
