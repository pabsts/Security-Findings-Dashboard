import reflex as rx
from app.states.dashboard_state import DashboardState
from app.states.app_detail_state import AppDetailState
from app.components.apps_grid import risk_badge
from app.components.findings_page import finding_row, FindingsState
from app.components.remediation_view import remediation_card
from app.states.remediation_state import RemediationState


def sub_tab_button(name: str) -> rx.Component:
    is_active = AppDetailState.active_sub_tab == name
    return rx.el.button(
        name,
        on_click=lambda: AppDetailState.set_active_sub_tab(name),
        class_name=rx.cond(
            is_active,
            "px-4 py-2 text-sm font-bold text-[#FF6F00] border-b-2 border-[#FF6F00]",
            "px-4 py-2 text-sm font-medium text-gray-500 hover:text-gray-700 hover:border-gray-300 border-b-2 border-transparent transition-colors",
        ),
    )


def app_stats_card(label: str, value: str) -> rx.Component:
    return rx.el.div(
        rx.el.p(label, class_name="text-xs font-bold text-gray-500 uppercase mb-1"),
        rx.el.p(value, class_name="text-xl font-bold text-gray-900"),
        class_name="bg-gray-50 p-4 rounded-lg",
    )


def overview_content() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(
                "Security Score Trend",
                class_name="text-lg font-bold text-gray-800 mb-4",
            ),
            rx.recharts.area_chart(
                rx.recharts.cartesian_grid(
                    vertical=False, stroke_dasharray="3 3", stroke="#E0E0E0"
                ),
                rx.recharts.area(
                    data_key="findings",
                    stroke="#FF6F00",
                    fill="#FF6F00",
                    fill_opacity=0.2,
                ),
                rx.recharts.x_axis(
                    data_key="date",
                    axis_line=False,
                    tick_line=False,
                    tick={"fontSize": 12, "fill": "#616161"},
                ),
                rx.recharts.y_axis(
                    axis_line=False,
                    tick_line=False,
                    tick={"fontSize": 12, "fill": "#616161"},
                ),
                data=AppDetailState.scan_history,
                height=250,
                width="100%",
            ),
            class_name="bg-white p-6 rounded-lg shadow-sm mb-6",
        ),
        rx.el.div(
            rx.el.h3(
                "Recent Activity", class_name="text-lg font-bold text-gray-800 mb-4"
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("scan", class_name="w-4 h-4 text-blue-500 mt-1"),
                    rx.el.div(
                        rx.el.p(
                            "Automated Scan Completed",
                            class_name="text-sm font-bold text-gray-900",
                        ),
                        rx.el.p(
                            "Found 2 new low severity issues",
                            class_name="text-xs text-gray-500",
                        ),
                        class_name="ml-3",
                    ),
                    rx.el.p("2h ago", class_name="text-xs text-gray-400 ml-auto"),
                    class_name="flex items-start p-3 border-b border-gray-100 last:border-0",
                ),
                rx.el.div(
                    rx.icon("check_check", class_name="w-4 h-4 text-green-500 mt-1"),
                    rx.el.div(
                        rx.el.p(
                            "Remediation Verified",
                            class_name="text-sm font-bold text-gray-900",
                        ),
                        rx.el.p(
                            "SQL Injection fix verified by Sarah Dev",
                            class_name="text-xs text-gray-500",
                        ),
                        class_name="ml-3",
                    ),
                    rx.el.p("1d ago", class_name="text-xs text-gray-400 ml-auto"),
                    class_name="flex items-start p-3 border-b border-gray-100 last:border-0",
                ),
                class_name="bg-white rounded-lg shadow-sm p-2",
            ),
        ),
    )


def findings_list_content() -> rx.Component:
    return rx.el.div(
        rx.el.table(
            rx.el.thead(
                rx.el.tr(
                    rx.el.th(
                        "ID",
                        class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase",
                    ),
                    rx.el.th(
                        "Finding",
                        class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase",
                    ),
                    rx.el.th(
                        "Severity",
                        class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase",
                    ),
                    rx.el.th(
                        "Status",
                        class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase",
                    ),
                    rx.el.th("", class_name="px-6 py-3"),
                ),
                class_name="bg-gray-50",
            ),
            rx.el.tbody(
                rx.foreach(FindingsState.findings, finding_row),
                class_name="bg-white divide-y divide-gray-200",
            ),
            class_name="min-w-full",
        ),
        class_name="bg-white rounded-lg shadow-sm overflow-hidden",
    )


def actions_list_content() -> rx.Component:
    return rx.el.div(
        rx.foreach(RemediationState.actions, remediation_card),
        class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6",
    )


def app_detail_view() -> rx.Component:
    app = DashboardState.selected_app_data
    return rx.el.div(
        rx.el.div(
            rx.el.button(
                rx.icon("arrow-left", class_name="w-4 h-4 mr-1"),
                "Back to Portfolio",
                on_click=lambda: DashboardState.select_app(""),
                class_name="flex items-center text-sm font-medium text-gray-500 hover:text-[#FF6F00] mb-6 transition-colors",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        app["name"], class_name="text-3xl font-bold text-gray-900 mb-2"
                    ),
                    rx.el.div(
                        risk_badge(app["risk_level"]),
                        rx.el.span(" | ", class_name="text-gray-300 mx-2"),
                        rx.el.span(
                            f"Last Scan: {app['last_scan']}",
                            class_name="text-sm text-gray-500",
                        ),
                        class_name="flex items-center",
                    ),
                ),
                rx.el.div(
                    rx.el.button(
                        rx.icon("scan", class_name="w-4 h-4 mr-2"),
                        "Scan Now",
                        class_name="flex items-center px-4 py-2 bg-[#FF6F00] text-white rounded-md font-medium hover:bg-[#F57C00] shadow-sm transition-colors",
                    ),
                    class_name="flex items-center gap-3",
                ),
                class_name="flex justify-between items-start mb-8",
            ),
            rx.el.div(
                app_stats_card("Total Findings", app["findings_count"]),
                app_stats_card("Critical", "2"),
                app_stats_card("Open Actions", "3"),
                app_stats_card("Security Score", "B+"),
                class_name="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8",
            ),
            rx.el.div(
                rx.el.div(
                    sub_tab_button("Overview"),
                    sub_tab_button("Findings"),
                    sub_tab_button("Remediation"),
                    sub_tab_button("History"),
                    class_name="flex space-x-1",
                ),
                class_name="border-b border-gray-200 mb-6",
            ),
            rx.match(
                AppDetailState.active_sub_tab,
                ("Overview", overview_content()),
                ("Findings", findings_list_content()),
                ("Remediation", actions_list_content()),
                overview_content(),
            ),
        ),
        class_name="flex-1 p-8 lg:p-10 ml-64 bg-[#F5F5F5] min-h-screen",
    )