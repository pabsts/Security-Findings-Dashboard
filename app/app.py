import reflex as rx
from app.components.sidebar import sidebar
from app.components.metrics_cards import metrics_grid
from app.components.charts import severity_chart
from app.components.apps_grid import applications_grid
from app.components.findings_page import findings_view
from app.components.remediation_view import remediation_view
from app.components.app_detail_view import app_detail_view
from app.states.dashboard_state import DashboardState


def dashboard_view() -> rx.Component:
    return rx.el.div(
        rx.el.header(
            rx.el.div(
                rx.el.h2(
                    "Dashboard Overview", class_name="text-2xl font-bold text-gray-900"
                ),
                rx.el.p(
                    "Security posture snapshot for Feb 29, 2024",
                    class_name="text-[#616161] text-sm mt-1",
                ),
                class_name="mb-8",
            )
        ),
        metrics_grid(),
        rx.el.div(
            rx.el.div(severity_chart(), class_name="w-full lg:col-span-2"),
            rx.el.div(
                rx.el.div(
                    rx.el.h3(
                        "Quick Actions",
                        class_name="text-lg font-bold text-gray-800 mb-4",
                    ),
                    rx.el.button(
                        rx.icon("scan", class_name="w-4 h-4 mr-2"),
                        "Start New Scan",
                        class_name="w-full flex items-center justify-center px-4 py-3 bg-[#FF6F00] text-white rounded-md font-medium hover:bg-[#F57C00] shadow transition-colors mb-3",
                    ),
                    rx.el.button(
                        rx.icon("download", class_name="w-4 h-4 mr-2"),
                        "Export Report",
                        class_name="w-full flex items-center justify-center px-4 py-3 bg-white border border-gray-300 text-gray-700 rounded-md font-medium hover:bg-gray-50 transition-colors",
                    ),
                    class_name="bg-white rounded-lg p-6 shadow-[0_2px_1px_-1px_rgba(0,0,0,0.2),0_1px_1px_0_rgba(0,0,0,0.14),0_1px_3px_0_rgba(0,0,0,0.12)] h-full",
                ),
                class_name="w-full lg:col-span-1",
            ),
            class_name="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8",
        ),
        applications_grid(),
        class_name="flex-1 p-8 lg:p-10 ml-64 bg-[#F5F5F5] min-h-screen",
    )


def index() -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.cond(
            DashboardState.selected_app_id != "",
            app_detail_view(),
            rx.cond(
                DashboardState.active_tab == "Findings",
                findings_view(),
                rx.cond(
                    DashboardState.active_tab == "Remediation",
                    remediation_view(),
                    dashboard_view(),
                ),
            ),
        ),
        class_name="font-sans bg-[#F5F5F5] flex flex-row",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Lato:wght@300;400;700;900&display=swap",
            rel="stylesheet",
        ),
        rx.el.style("""
            body {
                font-family: 'Lato', sans-serif;
            }
            """),
    ],
)
app.add_page(index, route="/")