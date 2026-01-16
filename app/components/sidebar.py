import reflex as rx
from app.states.dashboard_state import DashboardState


def nav_item(name: str) -> rx.Component:
    is_active = DashboardState.active_tab == name
    icon_map = {
        "Dashboard": "layout-dashboard",
        "Findings": "search",
        "Applications": "layers",
        "Remediation": "wrench",
        "Reports": "file-text",
    }
    return rx.el.button(
        rx.icon(
            tag=icon_map.get(name, "circle"),
            class_name=rx.cond(
                is_active, "w-5 h-5 mr-3 text-[#FF6F00]", "w-5 h-5 mr-3 text-[#616161]"
            ),
        ),
        rx.el.span(
            name,
            class_name=rx.cond(
                is_active, "font-bold text-[#FF6F00]", "font-medium text-[#616161]"
            ),
        ),
        on_click=lambda: DashboardState.set_active_tab(name),
        class_name=rx.cond(
            is_active,
            "flex items-center w-full px-4 py-3 bg-[#FF6F00]/10 rounded-r-full mb-1 border-l-4 border-[#FF6F00]",
            "flex items-center w-full px-4 py-3 hover:bg-gray-100 rounded-r-full mb-1 border-l-4 border-transparent transition-colors",
        ),
    )


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.icon("shield-alert", class_name="w-8 h-8 text-[#FF6F00] mr-2"),
            rx.el.h1(
                "SecGuard", class_name="text-xl font-bold tracking-tight text-gray-800"
            ),
            class_name="flex items-center px-6 h-16 border-b border-gray-200 bg-white",
        ),
        rx.el.nav(
            rx.el.div(
                rx.el.p(
                    "MENU",
                    class_name="px-6 py-4 text-xs font-bold text-gray-500 tracking-wider",
                ),
                rx.foreach(DashboardState.nav_items, nav_item),
                class_name="py-2 pr-4",
            ),
            class_name="flex-1 overflow-y-auto",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.img(
                    src=f"https://api.dicebear.com/9.x/initials/svg?seed=AdminUser",
                    class_name="w-10 h-10 rounded-full bg-gray-200",
                ),
                rx.el.div(
                    rx.el.p("Admin User", class_name="text-sm font-bold text-gray-800"),
                    rx.el.p("Security Lead", class_name="text-xs text-gray-500"),
                    class_name="ml-3",
                ),
                class_name="flex items-center",
            ),
            class_name="p-4 border-t border-gray-200 bg-gray-50",
        ),
        class_name="flex flex-col w-64 h-screen bg-white border-r border-gray-200 shadow-sm fixed left-0 top-0 z-20",
    )