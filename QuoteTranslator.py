import flet as ft

def main(page: ft.Page):

    ##Functions
    def change_language(e):
        selected_lang = e.control.value
        quote_text.value = quotes[selected_lang]
        page.update()

    ##Page Setup
    page.title = "Avatar Quote Translator"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    #Controls
    quotes = {
        "en": "Sometimes life is like this dark tunnel. You can't always see the light, but if you just keep moving, you will come to a better place.",
        "es": "A veces la vida es como este túnel oscuro. No siempre puedes ver la luz, pero si sigues avanzando, llegarás a un lugar mejor.",
        "fr": "Parfois, la vie est comme ce tunnel sombre. Tu ne peux pas toujours voir la lumière, mais si tu continues d’avancer, tu arriveras dans un endroit meilleur."
    }

    quote_text = ft.Text(
        value=quotes["en"],
        size=22,
        text_align=ft.TextAlign.CENTER
    )

    radio_group = ft.RadioGroup(
        content=ft.Column([
            ft.Radio(value="en", label="English"),
            ft.Radio(value="es", label="Spanish"),
            ft.Radio(value="fr", label="French"),
        ]),
        value="en",
        on_change=change_language
    )

    page.add(
        quote_text,
        ft.Text("Choose a language:"),
        radio_group
    )

ft.app(target=main)