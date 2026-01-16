import reflex as rx
from app.states.dashboard_state import DashboardState

TOOLTIP_PROPS = {
    "content_style": {
        "background": "white",
        "borderColor": "#E8E8E8",
        "borderRadius": "8px",
        "boxShadow": "0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1)",
        "fontFamily": "Lato, sans-serif",
        "fontSize": "0.875rem",
        "padding": "8px 12px",
    },
    "item_style": {"paddingBottom": "0px", "paddingTop": "0px"},
    "separator": "",
}


def severity_chart() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Severity Distribution", class_name="text-lg font-bold text-gray-800 mb-4"
        ),
        rx.el.div(
            rx.recharts.bar_chart(
                rx.recharts.cartesian_grid(
                    vertical=False, stroke_dasharray="3 3", stroke="#E0E0E0"
                ),
                rx.recharts.graphing_tooltip(**TOOLTIP_PROPS),
                rx.recharts.bar(data_key="count", fill="#FF6F00", radius=[4, 4, 0, 0]),
                rx.recharts.x_axis(
                    data_key="name",
                    axis_line=False,
                    tick_line=False,
                    tick={"fontSize": 12, "fill": "#616161"},
                    dy=10,
                ),
                rx.recharts.y_axis(
                    axis_line=False,
                    tick_line=False,
                    tick={"fontSize": 12, "fill": "#616161"},
                ),
                data=DashboardState.severity_distribution,
                height=300,
                width="100%",
            ),
            class_name="w-full h-[300px]",
        ),
        class_name="bg-white rounded-lg p-6 shadow-[0_2px_1px_-1px_rgba(0,0,0,0.2),0_1px_1px_0_rgba(0,0,0,0.14),0_1px_3px_0_rgba(0,0,0,0.12)]",
    )


def vulnerability_type_chart() -> rx.Component:
    from app.states.findings_state import FindingsState

    return rx.el.div(
        rx.el.h3(
            "Vulnerability Types", class_name="text-lg font-bold text-gray-800 mb-4"
        ),
        rx.el.div(
            rx.recharts.bar_chart(
                rx.recharts.cartesian_grid(
                    vertical=False, stroke_dasharray="3 3", stroke="#E0E0E0"
                ),
                rx.recharts.graphing_tooltip(**TOOLTIP_PROPS),
                rx.recharts.bar(
                    data_key="count", fill="#FF6F00", radius=[0, 4, 4, 0], bar_size=20
                ),
                rx.recharts.x_axis(
                    type_="number",
                    axis_line=False,
                    tick_line=False,
                    tick={"fontSize": 12, "fill": "#616161"},
                ),
                rx.recharts.y_axis(
                    data_key="name",
                    type_="category",
                    width=120,
                    axis_line=False,
                    tick_line=False,
                    tick={"fontSize": 12, "fill": "#616161"},
                ),
                data=FindingsState.type_distribution,
                layout="vertical",
                height=300,
                width="100%",
            ),
            class_name="w-full h-[300px]",
        ),
        class_name="bg-white rounded-lg p-6 shadow-[0_2px_1px_-1px_rgba(0,0,0,0.2),0_1px_1px_0_rgba(0,0,0,0.14),0_1px_3px_0_rgba(0,0,0,0.12)]",
    )


def findings_trend_chart() -> rx.Component:
    from app.states.findings_state import FindingsState

    return rx.el.div(
        rx.el.h3(
            "Findings Over Time (14 Days)",
            class_name="text-lg font-bold text-gray-800 mb-4",
        ),
        rx.el.div(
            rx.recharts.area_chart(
                rx.recharts.cartesian_grid(
                    vertical=False, stroke_dasharray="3 3", stroke="#E0E0E0"
                ),
                rx.recharts.graphing_tooltip(**TOOLTIP_PROPS),
                rx.recharts.area(
                    data_key="count",
                    stroke="#FF6F00",
                    fill="#FF6F00",
                    fill_opacity=0.2,
                    type_="monotone",
                ),
                rx.recharts.x_axis(
                    data_key="date",
                    axis_line=False,
                    tick_line=False,
                    tick={"fontSize": 12, "fill": "#616161"},
                    dy=10,
                    min_tick_gap=30,
                ),
                rx.recharts.y_axis(
                    axis_line=False,
                    tick_line=False,
                    tick={"fontSize": 12, "fill": "#616161"},
                    allow_decimals=False,
                ),
                data=FindingsState.findings_trend,
                height=300,
                width="100%",
            ),
            class_name="w-full h-[300px]",
        ),
        class_name="bg-white rounded-lg p-6 shadow-[0_2px_1px_-1px_rgba(0,0,0,0.2),0_1px_1px_0_rgba(0,0,0,0.14),0_1px_3px_0_rgba(0,0,0,0.12)]",
    )