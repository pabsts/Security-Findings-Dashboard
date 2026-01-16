import reflex as rx
from typing import TypedDict, Any
import datetime


class Finding(TypedDict):
    id: str
    title: str
    severity: str
    type: str
    status: str
    app_name: str
    date: str
    description: str


class TrendData(TypedDict):
    date: str
    count: int


class TypeData(TypedDict):
    name: str
    count: int


class FindingsState(rx.State):
    search_query: str = ""
    severity_filter: str = "All"
    type_filter: str = "All"
    status_filter: str = "All"
    findings: list[Finding] = [
        {
            "id": "FIND-2024-001",
            "title": "SQL Injection in Login",
            "severity": "Critical",
            "type": "SQL Injection",
            "status": "Open",
            "app_name": "Payment Gateway",
            "date": "2024-02-28",
            "description": "Unsanitized input in login form allows SQL injection.",
        },
        {
            "id": "FIND-2024-002",
            "title": "Cross-Site Scripting (XSS)",
            "severity": "High",
            "type": "XSS",
            "status": "In Progress",
            "app_name": "Customer Portal",
            "date": "2024-02-27",
            "description": "Stored XSS in user profile comments section.",
        },
        {
            "id": "FIND-2024-003",
            "title": "Weak Password Policy",
            "severity": "Medium",
            "type": "Authentication",
            "status": "Open",
            "app_name": "Internal Admin",
            "date": "2024-02-26",
            "description": "Password complexity requirements are not enforced.",
        },
        {
            "id": "FIND-2024-004",
            "title": "Outdated Library Usage",
            "severity": "Low",
            "type": "Dependency",
            "status": "Resolved",
            "app_name": "Marketing Site",
            "date": "2024-02-25",
            "description": "jQuery version 1.12 is known to have vulnerabilities.",
        },
        {
            "id": "FIND-2024-005",
            "title": "Information Exposure",
            "severity": "Medium",
            "type": "Information Disclosure",
            "status": "Open",
            "app_name": "API Gateway",
            "date": "2024-02-24",
            "description": "Stack trace exposed in 500 error response.",
        },
        {
            "id": "FIND-2024-006",
            "title": "Broken Access Control",
            "severity": "Critical",
            "type": "Authorization",
            "status": "Open",
            "app_name": "Payment Gateway",
            "date": "2024-02-28",
            "description": "Users can access other users' transaction history.",
        },
        {
            "id": "FIND-2024-007",
            "title": "CSRF Token Missing",
            "severity": "High",
            "type": "CSRF",
            "status": "In Progress",
            "app_name": "Legacy CRM",
            "date": "2024-02-22",
            "description": "Update profile form lacks anti-CSRF tokens.",
        },
        {
            "id": "FIND-2024-008",
            "title": "Hardcoded Credentials",
            "severity": "Critical",
            "type": "Secrets",
            "status": "Open",
            "app_name": "Data Pipeline",
            "date": "2024-02-20",
            "description": "AWS keys found in source code.",
        },
        {
            "id": "FIND-2024-009",
            "title": "Insecure Direct Object Reference",
            "severity": "High",
            "type": "Authorization",
            "status": "Verified",
            "app_name": "Customer Portal",
            "date": "2024-02-19",
            "description": "IDOR in invoice download endpoint.",
        },
        {
            "id": "FIND-2024-010",
            "title": "Missing Security Headers",
            "severity": "Low",
            "type": "Configuration",
            "status": "Open",
            "app_name": "Marketing Site",
            "date": "2024-02-18",
            "description": "HSTS and CSP headers are missing.",
        },
        {
            "id": "FIND-2024-011",
            "title": "SQL Injection in Search",
            "severity": "Critical",
            "type": "SQL Injection",
            "status": "Open",
            "app_name": "Inventory System",
            "date": "2024-02-15",
            "description": "Search query parameter vulnerable to SQLi.",
        },
        {
            "id": "FIND-2024-012",
            "title": "Reflected XSS",
            "severity": "Medium",
            "type": "XSS",
            "status": "Resolved",
            "app_name": "Partner API",
            "date": "2024-02-14",
            "description": "Search results reflect input without encoding.",
        },
    ]

    @rx.var
    def filtered_findings(self) -> list[Finding]:
        filtered = self.findings
        if self.search_query:
            query = self.search_query.lower()
            filtered = [
                f
                for f in filtered
                if query in f["title"].lower()
                or query in f["description"].lower()
                or query in f["app_name"].lower()
            ]
        if self.severity_filter != "All":
            filtered = [f for f in filtered if f["severity"] == self.severity_filter]
        if self.type_filter != "All":
            filtered = [f for f in filtered if f["type"] == self.type_filter]
        if self.status_filter != "All":
            filtered = [f for f in filtered if f["status"] == self.status_filter]
        return filtered

    @rx.var
    def severity_counts(self) -> dict[str, int]:
        counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
        for f in self.filtered_findings:
            if f["severity"] in counts:
                counts[f["severity"]] += 1
        return counts

    @rx.var
    def type_distribution(self) -> list[TypeData]:
        counts = {}
        for f in self.filtered_findings:
            t = f["type"]
            counts[t] = counts.get(t, 0) + 1
        return [{"name": k, "count": v} for k, v in counts.items()]

    @rx.var
    def findings_trend(self) -> list[TrendData]:
        date_counts = {}
        today = datetime.date(2024, 2, 29)
        for i in range(14):
            d = (today - datetime.timedelta(days=i)).isoformat()
            date_counts[d] = 0
        for f in self.filtered_findings:
            if f["date"] in date_counts:
                date_counts[f["date"]] += 1
        result = [{"date": d, "count": c} for d, c in date_counts.items()]
        result.sort(key=lambda x: x["date"])
        return result

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query

    @rx.event
    def set_severity_filter(self, value: str):
        self.severity_filter = value

    @rx.event
    def set_type_filter(self, value: str):
        self.type_filter = value

    @rx.event
    def set_status_filter(self, value: str):
        self.status_filter = value