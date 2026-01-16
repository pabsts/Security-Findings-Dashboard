import reflex as rx
from app.states.dashboard_state import DashboardState


def metric_card(
    title: str, value: str | int, subtitle: rx.Component, icon: str, color: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    title,
                    class_name="text-sm font-medium text-[#616161] uppercase tracking-wide",
                ),
                rx.icon(icon, class_name=f"w-6 h-6 text-[{color}] opacity-80"),
                class_name="flex justify-between items-start mb-2",
            ),
            rx.el.div(
                rx.el.span(value, class_name="text-3xl font-bold text-gray-900"),
                class_name="mb-2",
            ),
            subtitle,
        ),
        class_name="bg-white rounded-lg p-4 shadow-[0_2px_1px_-1px_rgba(0,0,0,0.2),0_1px_1px_0_rgba(0,0,0,0.14),0_1px_3px_0_rgba(0,0,0,0.12)] h-full border-t-4",
        style={"border-top-color": color},
    )


def metrics_grid() -> rx.Component:
    return rx.el.div(
        metric_card(
            "Total Findings",
            DashboardState.total_findings,
            rx.el.div(
                rx.icon("trending-up", class_name="w-4 h-4 text-red-500 mr-1"),
                rx.el.span(
                    f"{DashboardState.findings_trend} from last week",
                    class_name="text-xs font-medium text-red-600",
                ),
                class_name="flex items-center",
            ),
            "search",
            "#FF6F00",
        ),
        metric_card(
            "Critical Issues",
            DashboardState.critical_issues,
            rx.el.div(
                rx.el.span(
                    "Action Required",
                    class_name="px-2 py-0.5 bg-red-100 text-red-800 text-xs font-bold rounded-full",
                ),
                class_name="flex items-center",
            ),
            "flag_triangle_right",
            "#D32F2F",
        ),
        metric_card(
            "Remediation Rate",
            f"{DashboardState.remediation_rate}%",
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        class_name=f"h-1.5 rounded-full bg-[#FF6F00]",
                        style={"width": f"{DashboardState.remediation_rate}%"},
                    ),
                    class_name="w-full bg-gray-200 rounded-full h-1.5 mr-2",
                ),
                class_name="w-full mt-1",
            ),
            "square_check",
            "#388E3C",
        ),
        metric_card(
            "Compliance Score",
            f"{DashboardState.compliance_score}%",
            rx.el.div(
                rx.el.span(
                    "Good Standing", class_name="text-xs font-medium text-[#388E3C]"
                ),
                class_name="flex items-center",
            ),
            "shield-check",
            "#1976D2",
        ),
        class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8",
    )