import os
import threading
import webbrowser
from django.core.management import execute_from_command_line
import time

def run_django():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "myproject.settings")
    execute_from_command_line(["manage.py", "runserver", "127.0.0.1:8000"])

if __name__ == "__main__":
    # Start server in background
    t = threading.Thread(target=run_django, daemon=True)
    t.start()

    # Give server a moment to start
    time.sleep(2)

    # Open in browser
    webbrowser.open("http://127.0.0.1:8000")

    # Keep running forever
    while True:
        time.sleep(1)
