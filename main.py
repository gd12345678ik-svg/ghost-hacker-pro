
import re

from kivy.app import App
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


# GHOST HACKER PRO — SAFE DEMO
Window.clearcolor = (0.015, 0.015, 0.025, 1)

GREEN = (0.25, 1, 0.5, 1)
RED = (1, 0.12, 0.12, 1)
WHITE = (0.95, 0.95, 0.95, 1)


# 3000 ВЫМЫШЛЕННЫХ ДЕМО-ДОСЬЕ
DEMO_DATABASE = []

for i in range(1, 3001):
    DEMO_DATABASE.append({
        "case": f"GHP-{i:04d}",
        "alias": f"SUBJECT-{i:04d}",
        "zone": f"SIM-ZONE-{(i % 99) + 1:02d}",
        "device": f"DEVICE-DEMO-{i:04d}",
        "ip": f"192.0.2.{(i % 254) + 1}"
    })


class GhostHacker(App):

    def build(self):
        self.title = "GHOST HACKER PRO"

        self.layout = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(12)
        )

        self.timer_event = None
        self.phase = None
        self.remaining = 0
        self.flash = False

        self.phone_value = ""
        self.username_value = ""
        self.repeat_pattern = None

        self.show_home()

        return self.layout

    def make_label(self, text, color=WHITE, size=18, height=None):
        label = Label(
            text=text,
            color=color,
            font_size=f"{size}sp",
            halign="center",
            valign="middle",
            size_hint_y=None if height else 1,
            height=dp(height) if height else 0
        )
        label.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", (value[0] - dp(10), None))
        )
        return label

    # ГЛАВНЫЙ ЭКРАН
    def show_home(self):

        Window.clearcolor = (0.015, 0.015, 0.025, 1)
        self.layout.clear_widgets()

        self.layout.add_widget(
            self.make_label(
                "GHOST HACKER PRO",
                GREEN,
                28,
                65
            )
        )

        self.layout.add_widget(
            self.make_label(
                "CYBER HORROR SIMULATION",
                GREEN,
                15,
                35
            )
        )

        self.phone_input = TextInput(
            hint_text="+7XXXXXXXXXX",
            multiline=False,
            font_size="19sp",
            size_hint_y=None,
            height=dp(55),
            foreground_color=WHITE,
            hint_text_color=(0.5, 0.5, 0.5, 1),
            background_color=(0.08, 0.08, 0.12, 1),
            cursor_color=GREEN
        )

        self.layout.add_widget(self.phone_input)

        self.username_input = TextInput(
            hint_text="USER (MAX 5 SYMBOLS)",
            multiline=False,
            font_size="18sp",
            size_hint_y=None,
            height=dp(55),
            foreground_color=WHITE,
            hint_text_color=(0.5, 0.5, 0.5, 1),
            background_color=(0.08, 0.08, 0.12, 1)
        )

        self.username_input.bind(text=self.limit_username)
        self.layout.add_widget(self.username_input)

        self.status = self.make_label(
            "SYSTEM ONLINE\nWAITING FOR COMMAND",
            GREEN,
            17,
            80
        )

        self.layout.add_widget(self.status)

        self.start_button = Button(
            text="START NEW SEARCH",
            background_normal="",
            background_color=(0.45, 0.02, 0.06, 1),
            color=WHITE,
            font_size="18sp",
            size_hint_y=None,
            height=dp(60)
        )

        self.start_button.bind(on_press=self.start)
        self.layout.add_widget(self.start_button)

        reset_button = Button(
            text="RESET",
            background_normal="",
            background_color=(0.08, 0.12, 0.1, 1),
            color=GREEN,
            size_hint_y=None,
            height=dp(50)
        )

        reset_button.bind(on_press=self.reset)
        self.layout.add_widget(reset_button)

        self.layout.add_widget(
            self.make_label(
                "DEMO MODE | NO REAL DEVICE ACCESS",
                GREEN,
                12,
                35
            )
        )

    def limit_username(self, widget, value):
        if len(value) > 5:
            widget.text = value[:5]

    # ПРОВЕРКА ПОВТОРЯЮЩИХСЯ ЦИФР
    def detect_repeated_pattern(self, digits):

        sequence = digits[-8:]

        for length in range(1, 5):
            pattern = sequence[:length]

            if pattern * (8 // length) == sequence:
                return pattern

        return None

    # НАЧАЛО ПОИСКА
    def start(self, instance):

        phone = re.sub(
            r"[\s()-]",
            "",
            self.phone_input.text.strip()
        )

        username = self.username_input.text.strip()

        if not re.fullmatch(r"\+7\d{10}", phone):
            self.status.text = "INVALID PHONE FORMAT"
            return

        if not username or len(username) > 5:
            self.status.text = "USER: 1-5 CHARACTERS"
            return

        self.phone_value = phone
        self.username_value = username

        self.repeat_pattern = self.detect_repeated_pattern(
            phone[3:]
        )

        index = sum(ord(char) for char in phone) % 3000
        self.profile = DEMO_DATABASE[index]

        self.begin_phase("search", 30)

    # ЗАПУСК ЭТАПА
    def begin_phase(self, phase, seconds):

        if self.timer_event:
            self.timer_event.cancel()

        self.phase = phase
        self.remaining = seconds
        self.flash = False

        self.render_phase()

        self.timer_event = Clock.schedule_interval(
            self.tick,
            1
        )

    # ТАЙМЕР
    def tick(self, dt):

        self.remaining -= 1

        if self.phase == "warning":
            if self.remaining <= 0:
                Window.clearcolor = (0, 0, 0, 1)
                self.stop()
                return False

            self.render_warning()
            return True

        self.render_phase()

        if self.remaining <= 0:

            next_phases = {
                "search": ("erase", 5),
                "erase": ("black", 15),
                "black": ("camera", 7),
                "camera": ("dossier", 10),
                "dossier": ("warning", 20)
            }

            next_phase = next_phases.get(self.phase)

            if next_phase:
                self.begin_phase(
                    next_phase[0],
                    next_phase[1]
                )

            return False

        return True

    # ПОКАЗ ЭКРАНА
    def set_screen(
        self,
        title,
        body,
        title_color=GREEN,
        background=(0.01, 0.01, 0.02, 1)
    ):

        Window.clearcolor = background
        self.layout.clear_widgets()

        self.layout.add_widget(
            self.make_label(
                title,
                title_color,
                25,
                100
            )
        )

        self.layout.add_widget(
            self.make_label(
                body,
                WHITE,
                19
            )
        )

        self.layout.add_widget(
            self.make_label(
                "DEMO ONLY | NO REAL DATA DELETION",
                GREEN,
                11,
                40
            )
        )

    # ЭТАПЫ СИМУЛЯЦИИ
    def render_phase(self):

        if self.phase == "search":

            self.set_screen(
                "GHOST HACKER PRO",
                "ВЫ ИЩЕТЕ САМОГО СЕБЯ...\n\n"
                "VIRTUAL SEARCH\n\n"
                f"TIME LEFT: {self.remaining} SEC",
                GREEN
            )

        elif self.phase == "erase":

            self.set_screen(
                "DATA ERASURE",
                "ИМИТАЦИЯ УДАЛЕНИЯ ДАННЫХ\n\n"
                f"ОСТАЛОСЬ: {self.remaining} СЕК\n\n"
                "NO REAL DATA IS DELETED",
                RED
            )

        elif self.phase == "black":

            self.set_screen(
                "CAMERA DETECTED",
                "МЫ НАШЛИ ТВОЮ ВИДЕОКАМЕРУ\n\n"
                "15 SECOND BLACK SCREEN EFFECT\n\n"
                "DEMO MESSAGE",
                RED,
                (0, 0, 0, 1)
            )

        elif self.phase == "camera":

            self.set_screen(
                "CAMERA FEED",
                "[ DEMO CAMERA VIEW ]\n\n"
                "        ◉\n\n"
                "SIMULATED CAMERA EFFECT\n\n"
                "NO LIVE CAMERA ACCESS\n\n"
                f"{self.remaining} SEC",
                RED
            )

        elif self.phase == "dossier":

            p = self.profile

            repeated = (
                f"REPEATED PATTERN: {self.repeat_pattern}"
                if self.repeat_pattern
                else "PATTERN: NORMAL"
            )

            body = (
                "SUBJECT DOSSIER\n\n"
                f"CASE: {p['case']}\n"
                f"ALIAS: {p['alias']}\n"
                f"ZONE: {p['zone']}\n"
                f"DEVICE: {p['device']}\n"
                f"TEST IP: {p['ip']}\n\n"
                f"{repeated}\n\n"
                "ALL INFORMATION IS FICTIONAL\n\n"
                f"REPORT TIME: {self.remaining} SEC"
            )

            self.set_screen(
                "DOSSIER FOUND",
                body,
                RED
            )

    # ОБРАТНЫЙ ОТСЧЁТ 20 СЕКУНД
    # ПЕРВЫЕ 15 СЕКУНД — ПРЕДУПРЕЖДЕНИЕ
    # ПОСЛЕДНИЕ 5 СЕКУНД — ПОМЕХИ
    def render_warning(self):

        if self.remaining > 5:

            self.set_screen(
                "WARNING",
                "ДЕМО: УДАЛЕНИЕ ТЕЛЕФОНА ЧЕРЕЗ\n\n"
                f"{self.remaining}\n\n"
                "СЕКУНД\n\n"
                "THIS IS ONLY A SIMULATION",
                RED,
                (0.025, 0, 0, 1)
            )

        else:

            self.flash = not self.flash

            if self.flash:
                background = (0.16, 0, 0, 1)
            else:
                background = (0, 0, 0, 1)

            self.set_screen(
                "SIGNAL LOST",
                "SYSTEM INSTABILITY\n\n"
                f"COUNTDOWN: {self.remaining}\n\n"
                "DEMO EFFECT",
                RED,
                background
            )

    # СБРОС ПОЛЕЙ НА ГЛАВНОМ ЭКРАНЕ
    def reset(self, instance):

        self.phone_input.text = ""
        self.username_input.text = ""

        self.status.text = (
            "SYSTEM ONLINE\n"
            "WAITING FOR COMMAND"
        )

    def on_stop(self):

        if self.timer_event:
            self.timer_event.cancel()


if __name__ == "__main__":
    GhostHacker().run()
