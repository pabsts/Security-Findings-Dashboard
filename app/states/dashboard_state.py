import reflex as rx
from typing import TypedDict


class AppData(TypedDict):
    id: str
    name: str
    risk_level: str
    findings_count: int
    last_scan: str


class SeverityData(TypedDict):
    name: str
    count: int
    color: str


class DashboardState(rx.State):
    total_findings: int = 142
    findings_trend: int = 8
    critical_issues: int = 23
    remediation_rate: int = 67
    compliance_score: int = 82
    active_tab: str = "Dashboard"
    nav_items: list[str] = [
        "Dashboard",
        "Findings",
        "Applications",
        "Remediation",
        "Reports",
    ]
    severity_distribution: list[SeverityData] = [
        {"name": "Critical", "count": 23, "color": "#D32F2F"},
        {"name": "High", "count": 45, "color": "#FF6F00"},
        {"name": "Medium", "count": 52, "color": "#FBC02D"},
        {"name": "Low", "count": 22, "color": "#388E3C"},
    ]
    applications: list[AppData] = [
        {
            "id": "1",
            "name": "Payment Gateway Service",
            "risk_level": "Critical",
            "findings_count": 12,
            "last_scan": "2024-02-28",
        },
        {
            "id": "2",
            "name": "User Authentication API",
            "risk_level": "High",
            "findings_count": 8,
            "last_scan": "2024-02-27",
        },
        {
            "id": "3",
            "name": "Customer Portal",
            "risk_level": "Medium",
            "findings_count": 5,
            "last_scan": "2024-02-26",
        },
        {
            "id": "4",
            "name": "Inventory System",
            "risk_level": "Low",
            "findings_count": 2,
            "last_scan": "2024-02-25",
        },
        {
            "id": "5",
            "name": "Legacy CRM Wrapper",
            "risk_level": "Critical",
            "findings_count": 15,
            "last_scan": "2024-02-24",
        },
        {
            "id": "6",
            "name": "Notification Service",
            "risk_level": "Low",
            "findings_count": 1,
            "last_scan": "2024-02-28",
        },
        {
            "id": "7",
            "name": "Data Analytics Pipeline",
            "risk_level": "High",
            "findings_count": 7,
            "last_scan": "2024-02-23",
        },
        {
            "id": "8",
            "name": "Partner API",
            "risk_level": "Medium",
            "findings_count": 4,
            "last_scan": "2024-02-22",
        },
        {
            "id": "9",
            "name": "Internal Admin Tool",
            "risk_level": "Low",
            "findings_count": 0,
            "last_scan": "2024-02-28",
        },
        {
            "id": "10",
            "name": "Marketing Website",
            "risk_level": "Medium",
            "findings_count": 3,
            "last_scan": "2024-02-20",
        },
    ]
    selected_app_id: str = ""

    @rx.event
    def set_active_tab(self, tab: str):
        self.active_tab = tab
        self.selected_app_id = ""

    @rx.event
    def select_app(self, app_id: str):
        self.selected_app_id = app_id

    @rx.var
    def selected_app_data(self) -> AppData | dict:
        if not self.selected_app_id:
            return {}
        for app in self.applications:
            if app["id"] == self.selected_app_id:
                return app
        return {}