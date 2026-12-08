
import random
import re
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.clock import Clock
from kivy.core.window import Window

Window.clearcolor = (0.01, 0.035, 0.02, 1)

GREEN = (0.25, 1, 0.5, 1)
DARK = (0.02, 0.12, 0.06, 1)


class GhostHacker(App):

    def build(self):
        self.layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        self.title = Label(
            text="[b]GHOST HACKER PRO[/b]",
            markup=True,
            font_size="27sp",
            color=GREEN,
            size_hint_y=None,
            height=65
        )

        self.layout.add_widget(self.title)

        self.layout.add_widget(Label(
            text="CYBER SIMULATION V2.0",
            color=GREEN,
            size_hint_y=None,
            height=35
        ))

        self.phone = TextInput(
            hint_text="+7XXXXXXXXXX",
            multiline=False,
            font_size="20sp",
            size_hint_y=None,
            height=55
        )
        self.layout.add_widget(self.phone)

        self.username = TextInput(
            hint_text="USER (максимум 5 символов)",
            multiline=False,
            size_hint_y=None,
            height=55
        )
        self.layout.add_widget(self.username)

        self.status = Label(
            text="SYSTEM ONLINE\nWAITING FOR COMMAND",
            color=GREEN,
            font_size="16sp"
        )
        self.layout.add_widget(self.status)

        self.start_button = Button(
            text="START SIMULATION",
            background_color=DARK,
            color=GREEN,
            size_hint_y=None,
            height=60
        )
        self.start_button.bind(on_press=self.start)
        self.layout.add_widget(self.start_button)

        self.reset_button = Button(
            text="RESTART",
            background_color=DARK,
            color=GREEN,
            size_hint_y=None,
            height=55
        )
        self.reset_button.bind(on_press=self.reset)
        self.layout.add_widget(self.reset_button)

        self.layout.add_widget(Label(
            text="GHOST_01 | SAFE MODE",
            color=GREEN,
            size_hint_y=None,
            height=35
        ))

        return self.layout

    def start(self, instance):
        phone = self.phone.text.replace(" ", "")
        user = self.username.text.strip()

        if not re.fullmatch(r"\+7\d{10}", phone):
            self.status.text = "INVALID PHONE FORMAT"
            return

        digits = phone[2:]

        if re.search(r"(\d)\1{3,}", digits):
            self.status.text = "NUMBER NOT FOUND"
            return

        if re.search(r"(\d{2,4})\1{2,}", digits):
            self.status.text = "NUMBER NOT FOUND"
            return

        if not user or len(user) > 5:
            self.status.text = "USER: 1-5 CHARACTERS"
            return

        self.start_button.disabled = True
        self.seconds = 30
        self.status.text = "SIMULATION STARTED"

        Clock.schedule_interval(self.tick, 1)

    def tick(self, dt):
        self.seconds -= 1

        self.status.text = (
            "VIRTUAL CODE SIMULATION\n"
            "TIME LEFT: " + str(self.seconds) + " SEC"
        )

        if self.seconds <= 0:
            self.status.text = (
                "SIMULATION COMPLETE\n"
                "DEMO DATA GENERATED\n"
                "NO REAL DEVICE ACCESSED"
            )
            self.start_button.disabled = False
            return False

        return True

    def reset(self, instance):
        self.seconds = 0
        self.status.text = "SYSTEM ONLINE\nWAITING FOR COMMAND"
        self.start_button.disabled = False
        self.phone.text = ""
        self.username.text = ""


if __name__ == "__main__":
    GhostHacker().run()
