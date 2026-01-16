import reflex as rx
from app.states.findings_state import FindingsState, Finding
from app.components.charts import vulnerability_type_chart, findings_trend_chart


def severity_card(title: str, count: int, color: str, bg_color: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.span(
                title,
                class_name="text-sm font-medium text-gray-600 uppercase tracking-wide",
            ),
            rx.icon("shield-alert", class_name=f"w-5 h-5 text-{color}-600 opacity-80"),
            class_name="flex justify-between items-center mb-2",
        ),
        rx.el.div(
            rx.el.span(f"{count}", class_name="text-3xl font-bold text-gray-900"),
            class_name="flex items-baseline",
        ),
        class_name=f"bg-white p-4 rounded-lg shadow-[0_1px_3px_rgba(0,0,0,0.12)] border-t-4 border-{color}-500 relative overflow-hidden",
    )


def filter_select(
    label: str, options: list[str], value: str, on_change: rx.event.EventType
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label, class_name="block text-xs font-bold text-gray-500 mb-1 uppercase"
        ),
        rx.el.select(
            rx.foreach(options, lambda opt: rx.el.option(opt, value=opt)),
            value=value,
            on_change=on_change,
            class_name="block w-full pl-3 pr-10 py-2 text-base border-gray-300 focus:outline-none focus:ring-[#FF6F00] focus:border-[#FF6F00] sm:text-sm rounded-md bg-gray-50",
        ),
        class_name="w-full sm:w-48",
    )


def status_pill(status: str) -> rx.Component:
    return rx.match(
        status,
        (
            "Open",
            rx.el.span(
                "Open",
                class_name="px-2 py-1 text-xs font-bold rounded-full bg-red-100 text-red-800",
            ),
        ),
        (
            "In Progress",
            rx.el.span(
                "In Progress",
                class_name="px-2 py-1 text-xs font-bold rounded-full bg-blue-100 text-blue-800",
            ),
        ),
        (
            "Resolved",
            rx.el.span(
                "Resolved",
                class_name="px-2 py-1 text-xs font-bold rounded-full bg-green-100 text-green-800",
            ),
        ),
        (
            "Verified",
            rx.el.span(
                "Verified",
                class_name="px-2 py-1 text-xs font-bold rounded-full bg-purple-100 text-purple-800",
            ),
        ),
        rx.el.span(
            status,
            class_name="px-2 py-1 text-xs font-bold rounded-full bg-gray-100 text-gray-800",
        ),
    )


def severity_badge(level: str) -> rx.Component:
    return rx.match(
        level,
        (
            "Critical",
            rx.el.span(
                "Critical",
                class_name="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-red-100 text-red-800",
            ),
        ),
        (
            "High",
            rx.el.span(
                "High",
                class_name="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-orange-100 text-orange-800",
            ),
        ),
        (
            "Medium",
            rx.el.span(
                "Medium",
                class_name="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-yellow-100 text-yellow-800",
            ),
        ),
        (
            "Low",
            rx.el.span(
                "Low",
                class_name="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800",
            ),
        ),
        rx.el.span(level),
    )


def finding_row(finding: Finding) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.div(finding["id"], class_name="font-mono text-xs text-gray-500"),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.div(finding["title"], class_name="text-sm font-medium text-gray-900"),
            rx.el.div(finding["app_name"], class_name="text-xs text-gray-500"),
            class_name="px-6 py-4",
        ),
        rx.el.td(
            severity_badge(finding["severity"]),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.span(finding["type"], class_name="text-sm text-gray-500"),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            status_pill(finding["status"]), class_name="px-6 py-4 whitespace-nowrap"
        ),
        rx.el.td(
            rx.el.span(finding["date"], class_name="text-sm text-gray-500"),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.button(
                "Details",
                class_name="text-[#FF6F00] hover:text-[#E65100] font-medium text-sm",
            ),
            class_name="px-6 py-4 whitespace-nowrap text-right",
        ),
        class_name="hover:bg-gray-50 transition-colors border-b border-gray-100 last:border-0",
    )


def findings_view() -> rx.Component:
    return rx.el.div(
        rx.el.header(
            rx.el.div(
                rx.el.h2(
                    "Security Findings", class_name="text-2xl font-bold text-gray-900"
                ),
                rx.el.p(
                    "Detailed analysis of security vulnerabilities across your portfolio",
                    class_name="text-[#616161] text-sm mt-1",
                ),
                class_name="mb-8",
            )
        ),
        rx.el.div(
            severity_card(
                "Critical", FindingsState.severity_counts["Critical"], "red", "red-50"
            ),
            severity_card(
                "High", FindingsState.severity_counts["High"], "orange", "orange-50"
            ),
            severity_card(
                "Medium", FindingsState.severity_counts["Medium"], "yellow", "yellow-50"
            ),
            severity_card(
                "Low", FindingsState.severity_counts["Low"], "green", "green-50"
            ),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-8",
        ),
        rx.el.div(
            rx.el.div(vulnerability_type_chart(), class_name="lg:col-span-1"),
            rx.el.div(findings_trend_chart(), class_name="lg:col-span-2"),
            class_name="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "search",
                            class_name="w-4 h-4 absolute left-3 top-3 text-gray-400",
                        ),
                        rx.el.input(
                            placeholder="Search findings...",
                            on_change=FindingsState.set_search_query,
                            class_name="pl-10 pr-4 py-2 w-full border border-gray-300 rounded-md focus:outline-none focus:ring-1 focus:ring-[#FF6F00] focus:border-[#FF6F00] text-sm",
                            default_value=FindingsState.search_query,
                        ),
                        class_name="relative w-full md:w-64 mb-4 md:mb-0 mr-4",
                    ),
                    rx.el.div(
                        filter_select(
                            "Severity",
                            ["All", "Critical", "High", "Medium", "Low"],
                            FindingsState.severity_filter,
                            FindingsState.set_severity_filter,
                        ),
                        filter_select(
                            "Status",
                            ["All", "Open", "In Progress", "Verified", "Resolved"],
                            FindingsState.status_filter,
                            FindingsState.set_status_filter,
                        ),
                        filter_select(
                            "Type",
                            [
                                "All",
                                "SQL Injection",
                                "XSS",
                                "Authentication",
                                "CSRF",
                                "Secrets",
                                "Authorization",
                            ],
                            FindingsState.type_filter,
                            FindingsState.set_type_filter,
                        ),
                        class_name="flex flex-wrap gap-4",
                    ),
                    class_name="flex flex-col md:flex-row md:items-end justify-between mb-6",
                ),
                rx.el.div(
                    rx.el.table(
                        rx.el.thead(
                            rx.el.tr(
                                rx.el.th(
                                    "ID",
                                    class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Finding",
                                    class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Severity",
                                    class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Type",
                                    class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Status",
                                    class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Detected",
                                    class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th("", class_name="px-6 py-3 text-right"),
                                class_name="bg-gray-50 border-b border-gray-200",
                            )
                        ),
                        rx.el.tbody(
                            rx.foreach(FindingsState.filtered_findings, finding_row),
                            class_name="bg-white divide-y divide-gray-200",
                        ),
                        class_name="min-w-full divide-y divide-gray-200",
                    ),
                    class_name="overflow-x-auto",
                ),
                class_name="p-6",
            ),
            class_name="bg-white rounded-lg shadow-[0_2px_1px_-1px_rgba(0,0,0,0.2),0_1px_1px_0_rgba(0,0,0,0.14),0_1px_3px_0_rgba(0,0,0,0.12)] overflow-hidden",
        ),
        class_name="flex-1 p-8 lg:p-10 ml-64 bg-[#F5F5F5] min-h-screen",
    )