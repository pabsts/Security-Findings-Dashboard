import reflex as rx
from app.states.remediation_state import RemediationState, RemediationAction
from app.components.findings_page import filter_select


def status_card(title: str, count: int, color: str, icon: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(icon, class_name=f"w-6 h-6 text-{color}-600"),
                class_name=f"p-2 bg-{color}-100 rounded-lg mr-3",
            ),
            rx.el.div(
                rx.el.p(title, class_name="text-xs font-bold text-gray-500 uppercase"),
                rx.el.p(count, class_name="text-2xl font-bold text-gray-900"),
                class_name="flex flex-col",
            ),
            class_name="flex items-center",
        ),
        class_name="bg-white rounded-lg p-4 shadow-[0_2px_1px_-1px_rgba(0,0,0,0.2),0_1px_1px_0_rgba(0,0,0,0.14),0_1px_3px_0_rgba(0,0,0,0.12)]",
    )


def action_priority_badge(priority: str) -> rx.Component:
    return rx.match(
        priority,
        (
            "Critical",
            rx.el.span(
                "Critical",
                class_name="px-2 py-1 text-[10px] font-bold uppercase tracking-wider rounded bg-red-100 text-red-800 border border-red-200",
            ),
        ),
        (
            "High",
            rx.el.span(
                "High",
                class_name="px-2 py-1 text-[10px] font-bold uppercase tracking-wider rounded bg-orange-100 text-orange-800 border border-orange-200",
            ),
        ),
        (
            "Medium",
            rx.el.span(
                "Medium",
                class_name="px-2 py-1 text-[10px] font-bold uppercase tracking-wider rounded bg-yellow-100 text-yellow-800 border border-yellow-200",
            ),
        ),
        (
            "Low",
            rx.el.span(
                "Low",
                class_name="px-2 py-1 text-[10px] font-bold uppercase tracking-wider rounded bg-green-100 text-green-800 border border-green-200",
            ),
        ),
        rx.el.span(priority),
    )


def action_status_badge(status: str) -> rx.Component:
    return rx.match(
        status,
        (
            "Completed",
            rx.el.span(
                "Completed",
                class_name="px-2 py-1 text-xs font-bold rounded-full bg-green-100 text-green-800 flex items-center gap-1",
            ),
        ),
        (
            "Verified",
            rx.el.span(
                "Verified",
                class_name="px-2 py-1 text-xs font-bold rounded-full bg-purple-100 text-purple-800 flex items-center gap-1",
            ),
        ),
        (
            "In Progress",
            rx.el.span(
                "In Progress",
                class_name="px-2 py-1 text-xs font-bold rounded-full bg-blue-100 text-blue-800 flex items-center gap-1",
            ),
        ),
        (
            "Overdue",
            rx.el.span(
                "Overdue",
                class_name="px-2 py-1 text-xs font-bold rounded-full bg-red-100 text-red-800 flex items-center gap-1",
            ),
        ),
        rx.el.span(
            status,
            class_name="px-2 py-1 text-xs font-bold rounded-full bg-gray-100 text-gray-800",
        ),
    )


def remediation_card(action: RemediationAction) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                action_priority_badge(action["priority"]),
                rx.el.span(
                    f"Due {action['due_date']}",
                    class_name="text-xs text-gray-500 font-medium",
                ),
                class_name="flex justify-between items-center mb-2",
            ),
            rx.el.h4(
                action["title"], class_name="text-base font-bold text-gray-900 mb-1"
            ),
            rx.el.p(action["app_name"], class_name="text-xs text-gray-500 mb-4"),
            rx.el.div(
                rx.el.div(
                    rx.el.img(
                        src=f"https://api.dicebear.com/9.x/initials/svg?seed={action['assignee']}",
                        class_name="w-6 h-6 rounded-full bg-gray-200 mr-2",
                    ),
                    rx.el.span(
                        action["assignee"],
                        class_name="text-xs font-medium text-gray-700",
                    ),
                    class_name="flex items-center",
                ),
                action_status_badge(action["status"]),
                class_name="flex justify-between items-center pt-3 border-t border-gray-100",
            ),
            class_name="flex flex-col h-full",
        ),
        class_name="bg-white rounded-lg p-5 shadow-[0_2px_1px_-1px_rgba(0,0,0,0.2),0_1px_1px_0_rgba(0,0,0,0.14),0_1px_3px_0_rgba(0,0,0,0.12)] hover:shadow-md transition-shadow border-l-4 border-[#FF6F00]",
    )


def remediation_view() -> rx.Component:
    return rx.el.div(
        rx.el.header(
            rx.el.div(
                rx.el.h2(
                    "Remediation Actions", class_name="text-2xl font-bold text-gray-900"
                ),
                rx.el.p(
                    "Track and manage security fixes across your portfolio",
                    class_name="text-[#616161] text-sm mt-1",
                ),
                class_name="mb-8",
            )
        ),
        rx.el.div(
            status_card(
                "In Progress",
                RemediationState.status_counts["In Progress"],
                "blue",
                "loader",
            ),
            status_card(
                "Pending", RemediationState.status_counts["Pending"], "orange", "clock"
            ),
            status_card(
                "Overdue",
                RemediationState.status_counts["Overdue"],
                "red",
                "badge_alert",
            ),
            status_card(
                "Completed",
                RemediationState.status_counts["Completed"],
                "green",
                "check_check",
            ),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-8",
        ),
        rx.el.div(
            rx.el.div(
                filter_select(
                    "Time Range",
                    ["7 Days", "30 Days", "90 Days", "All Time"],
                    RemediationState.time_range_filter,
                    RemediationState.set_time_range_filter,
                ),
                filter_select(
                    "Status",
                    [
                        "All",
                        "Pending",
                        "In Progress",
                        "Completed",
                        "Verified",
                        "Overdue",
                    ],
                    RemediationState.status_filter,
                    RemediationState.set_status_filter,
                ),
                filter_select(
                    "Priority",
                    ["All", "Critical", "High", "Medium", "Low"],
                    RemediationState.priority_filter,
                    RemediationState.set_priority_filter,
                ),
                class_name="flex flex-wrap gap-4",
            ),
            class_name="bg-white p-4 rounded-lg shadow-sm mb-6 flex items-center justify-between",
        ),
        rx.el.div(
            rx.foreach(RemediationState.filtered_actions, remediation_card),
            class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6",
        ),
        class_name="flex-1 p-8 lg:p-10 ml-64 bg-[#F5F5F5] min-h-screen",
    )