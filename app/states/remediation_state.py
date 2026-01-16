import reflex as rx
from typing import TypedDict


class RemediationAction(TypedDict):
    id: str
    title: str
    app_name: str
    app_id: str
    status: str
    priority: str
    due_date: str
    assignee: str


class RemediationState(rx.State):
    status_filter: str = "All"
    priority_filter: str = "All"
    time_range_filter: str = "30 Days"
    actions: list[RemediationAction] = [
        {
            "id": "REM-001",
            "title": "Upgrade jQuery Library",
            "app_name": "Marketing Website",
            "app_id": "10",
            "status": "In Progress",
            "priority": "High",
            "due_date": "2024-03-05",
            "assignee": "Sarah Dev",
        },
        {
            "id": "REM-002",
            "title": "Patch SQL Injection Vulnerability",
            "app_name": "Payment Gateway Service",
            "app_id": "1",
            "status": "Pending",
            "priority": "Critical",
            "due_date": "2024-03-01",
            "assignee": "Mike Sec",
        },
        {
            "id": "REM-003",
            "title": "Implement CSRF Tokens",
            "app_name": "Legacy CRM Wrapper",
            "app_id": "5",
            "status": "Overdue",
            "priority": "High",
            "due_date": "2024-02-28",
            "assignee": "John Doe",
        },
        {
            "id": "REM-004",
            "title": "Rotate AWS Keys",
            "app_name": "Data Analytics Pipeline",
            "app_id": "7",
            "status": "Completed",
            "priority": "Critical",
            "due_date": "2024-02-20",
            "assignee": "DevOps Team",
        },
        {
            "id": "REM-005",
            "title": "Enable Multi-Factor Authentication",
            "app_name": "User Authentication API",
            "app_id": "2",
            "status": "In Progress",
            "priority": "Medium",
            "due_date": "2024-03-10",
            "assignee": "Identity Team",
        },
        {
            "id": "REM-006",
            "title": "Fix IDOR in Invoice Endpoint",
            "app_name": "Customer Portal",
            "app_id": "3",
            "status": "Verified",
            "priority": "High",
            "due_date": "2024-02-25",
            "assignee": "Sarah Dev",
        },
        {
            "id": "REM-007",
            "title": "Add Content Security Policy",
            "app_name": "Marketing Website",
            "app_id": "10",
            "status": "Pending",
            "priority": "Low",
            "due_date": "2024-03-15",
            "assignee": "Frontend Team",
        },
    ]

    @rx.var
    def filtered_actions(self) -> list[RemediationAction]:
        filtered = self.actions
        if self.status_filter != "All":
            filtered = [a for a in filtered if a["status"] == self.status_filter]
        if self.priority_filter != "All":
            filtered = [a for a in filtered if a["priority"] == self.priority_filter]
        return filtered

    @rx.var
    def status_counts(self) -> dict[str, int]:
        counts = {
            "Pending": 0,
            "In Progress": 0,
            "Completed": 0,
            "Verified": 0,
            "Overdue": 0,
        }
        for a in self.actions:
            if a["status"] in counts:
                counts[a["status"]] += 1
        return counts

    @rx.event
    def set_status_filter(self, value: str):
        self.status_filter = value

    @rx.event
    def set_priority_filter(self, value: str):
        self.priority_filter = value

    @rx.event
    def set_time_range_filter(self, value: str):
        self.time_range_filter = value