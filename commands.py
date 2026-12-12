import webbrowser


class CommandExecutor:

    def __init__(self):
        self.websites = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "github": "https://github.com"
        }

    def execute(self, text):
        command = text.lower().strip().rstrip(".!?")

        for name, url in self.websites.items():
            if command == f"open {name}":
                webbrowser.open(url)
                print(f"Vassist: Opening {name}")
                return True

        return False