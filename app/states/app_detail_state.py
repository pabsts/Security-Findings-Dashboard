import reflex as rx
from typing import TypedDict


class ScanHistory(TypedDict):
    date: str
    findings: int
    risk: str


class AppDetailState(rx.State):
    active_sub_tab: str = "Overview"
    scan_history: list[ScanHistory] = [
        {"date": "2024-02-28", "findings": 12, "risk": "Critical"},
        {"date": "2024-02-21", "findings": 15, "risk": "Critical"},
        {"date": "2024-02-14", "findings": 18, "risk": "Critical"},
        {"date": "2024-02-07", "findings": 20, "risk": "High"},
    ]

    @rx.event
    def set_active_sub_tab(self, tab: str):
        self.active_sub_tab = tab