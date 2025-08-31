import os
import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.config import Config
from kivy.lang import Builder

# Prevent unwanted multitouch behavior
Config.set('input', 'mouse', 'mouse,multitouch_on_demand')

# Load KV layout
Builder.load_file("main.kv")

class RPSGame(BoxLayout):
    user_score = 0
    ai_score = 0

    def get_result(self, user, ai):
        if user == ai:
            return "It's a draw!"
        elif (user == "rock" and ai == "scissors") or \
             (user == "paper" and ai == "rock") or \
             (user == "scissors" and ai == "paper"):
            return "You win!"
        else:
            return "AI wins!"

    def play(self, choice):
        ai_choice = random.choice(["rock", "paper", "scissors"])
        result = self.get_result(choice, ai_choice)

        base = r"E:\MLSA pro\IMAGES"

        # Set avatars
        self.ids.user_hand.source = os.path.join(base, "user1.png")
        self.ids.ai_hand.source = os.path.join(base, "ai1.webp")

        # Combo image mapping
        combo_map = {
            ("paper", "paper"): "pap-pap.png",
            ("paper", "rock"): "pap-rock.png",
            ("paper", "scissors"): "pap-sis.png",
            ("rock", "paper"): "rock-pap.png",
            ("rock", "rock"): "rock-rock.png",
            ("rock", "scissors"): "rock-sis.png",
            ("scissors", "paper"): "sis-pap.png",
            ("scissors", "rock"): "sis-rock.png",
            ("scissors", "scissors"): "sis-sis.png"
        }

        combo_filename = combo_map.get((choice, ai_choice), "")
        combo_path = os.path.join(base, combo_filename)
        self.ids.combo_img.source = combo_path if os.path.exists(combo_path) else ""

        self.ids.result_label.text = result

        if result == "You win!":
            self.user_score += 1
        elif result == "AI wins!":
            self.ai_score += 1

        self.ids.user_score.text = str(self.user_score)
        self.ids.ai_score.text = str(self.ai_score)

class RPSApp(App):
    def build(self):
        return RPSGame()

if __name__ == "__main__":
    RPSApp().run()




