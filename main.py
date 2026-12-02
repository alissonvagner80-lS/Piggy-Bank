from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.metrics import dp


class PiggyBankApp(App):

    def build(self):
        Window.clearcolor = (0.04, 0.05, 0.07, 1)

        layout = BoxLayout(
            orientation="vertical",
            padding=dp(25),
            spacing=dp(20)
        )

        titulo = Label(
            text="[b]PIGGY BANK[/b]",
            markup=True,
            font_size=dp(30),
            color=(0.2, 1, 0.5, 1),
            size_hint=(1, 0.25)
        )

        subtitulo = Label(
            text="Seu dinheiro sob controle",
            font_size=dp(16),
            color=(0.8, 0.8, 0.8, 1),
            size_hint=(1, 0.15)
        )

        botao = Button(
            text="COMEÇAR",
            font_size=dp(18),
            size_hint=(1, 0.2),
            background_normal="",
            background_color=(0.1, 0.8, 0.35, 1),
            color=(0.03, 0.04, 0.05, 1)
        )

        layout.add_widget(titulo)
        layout.add_widget(subtitulo)
        layout.add_widget(botao)

        return layout


if __name__ == "__main__":
    PiggyBankApp().run()
