import flet as ft
from datetime import datetime

def app(page: ft.Page):

    history = []

    plain_text = ft.Text(value="Hello word!")

    def change_theme(e):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
        else:
            page.theme_mode = ft.ThemeMode.DARK
        page.update()

    icon_button = ft.IconButton(icon=ft.Icons.SMART_BUTTON, on_click=change_theme)

    def update_text():
        if history:
            plain_text.color = None
            plain_text.value = "\n".join(history)
        else:
            plain_text.value = "История пуста!"
            plain_text.color = ft.Colors.RED_600
        page.update()

    def change(e):
        txt = user_input.value.strip()
        user_input.value = ""

        if txt:
            now = datetime.now()
            time_str = now.strftime("%Y:%m:%d - %H:%M:%S")
            greeting = f"{time_str} - Привет, {txt}!"
            history.append(greeting)
        else:
            plain_text.value = "Введите правильное имя"
            plain_text.color = ft.Colors.RED_600
            page.update()
            return

        update_text()

    def delete_last(e):
        if history:
            history.pop()
        update_text()

    btn = ft.TextButton("Отправить", on_click=change)
    delete_btn = ft.TextButton("Удалить последнее", on_click=delete_last)

    user_input = ft.TextField(label="Enter your name", on_submit=change)

    page.add(btn, delete_btn, user_input, plain_text, icon_button)

ft.run(app)
