import reflex as rx
from app.states.dashboard_state import DashboardState, AppData


def risk_badge(level: str) -> rx.Component:
    return rx.match(
        level,
        (
            "Critical",
            rx.el.span(
                "Critical",
                class_name="px-2 py-1 text-xs font-bold rounded bg-red-100 text-red-800",
            ),
        ),
        (
            "High",
            rx.el.span(
                "High",
                class_name="px-2 py-1 text-xs font-bold rounded bg-orange-100 text-orange-800",
            ),
        ),
        (
            "Medium",
            rx.el.span(
                "Medium",
                class_name="px-2 py-1 text-xs font-bold rounded bg-yellow-100 text-yellow-800",
            ),
        ),
        (
            "Low",
            rx.el.span(
                "Low",
                class_name="px-2 py-1 text-xs font-bold rounded bg-green-100 text-green-800",
            ),
        ),
        rx.el.span(level),
    )


def app_card(app: AppData) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("box", class_name="w-5 h-5 text-gray-500"),
                class_name="p-2 bg-gray-100 rounded-md mr-3",
            ),
            rx.el.div(
                rx.el.h4(app["name"], class_name="font-bold text-gray-900 truncate"),
                rx.el.p(
                    f"Last Scan: {app['last_scan']}", class_name="text-xs text-gray-500"
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex items-center mb-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p("Risk Level", class_name="text-xs text-gray-500 mb-1"),
                risk_badge(app["risk_level"]),
                class_name="flex flex-col",
            ),
            rx.el.div(
                rx.el.p("Findings", class_name="text-xs text-gray-500 mb-1 text-right"),
                rx.el.p(
                    app["findings_count"],
                    class_name="text-lg font-bold text-gray-800 text-right",
                ),
                class_name="flex flex-col",
            ),
            class_name="flex justify-between items-end pt-3 border-t border-gray-100",
        ),
        on_click=lambda: DashboardState.select_app(app["id"]),
        class_name="bg-white rounded-lg p-5 shadow-[0_2px_1px_-1px_rgba(0,0,0,0.2),0_1px_1px_0_rgba(0,0,0,0.14),0_1px_3px_0_rgba(0,0,0,0.12)] hover:shadow-[0_5px_5px_-3px_rgba(0,0,0,0.2),0_8px_10px_1px_rgba(0,0,0,0.14),0_3px_14px_2px_rgba(0,0,0,0.12)] transition-shadow duration-200 cursor-pointer border border-transparent hover:border-[#FF6F00]/20",
    )


def applications_grid() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Portfolio Applications", class_name="text-lg font-bold text-gray-800 mb-4"
        ),
        rx.el.div(
            rx.foreach(DashboardState.applications, app_card),
            class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6",
        ),
        class_name="mt-8",
    )