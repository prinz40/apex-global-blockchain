import webbrowser
import os
import threading
from network import app

def start_browser():
    # This automatically opens your APEX VAULT when the app starts
    webbrowser.open('http://127.0.0.1:5000')

if __name__ == '__main__':
    # Start the "Brain" (Flask) and the "Eyes" (Browser) at the same time
    threading.Timer(1.25, start_browser).start()
    app.run(port=5000)
