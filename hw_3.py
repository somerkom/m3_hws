import flet as ft
from datetime import datetime

def app (page: ft.Page):
    # button = ft.Button("button")
    plain_text = ft.Text(value="Hello word!")
    # page.theme_mode = ft.ThemeMode.LIGHT


    def change_theme(e):

        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
        else:
            page.theme_mode = ft.ThemeMode.DARK

    icon_button = ft.IconButton(icon=ft.Icons.SMART_BUTTON, on_click=change_theme)

    def change(e):
        txt = user_input.value.strip()
        user_input.value = ""


        if txt:
            now = datetime.now()
            time_str = now.strftime("%Y:%m:%d - %H:%M:%S")

            plain_text.color =None
            plain_text.value = f"{time_str} - Привет, {txt}!"
        else:
            plain_text.value = f"Введите правильное имя {user_input.value}"
            plain_text.color = ft.Colors.RED_600

        page.update()

    # button.content = "Другая кнопка"
    # button.color = ft.Colors.GREEN_900

    btn = ft.TextButton("Отправить", on_click=change)
    user_input = ft.TextField(label="Enter your name", on_submit=change)
    page.add( btn, user_input, plain_text, icon_button)

ft.run(app)