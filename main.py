# main.py
from tkinterdnd2 import TkinterDnD
from ui import MediaPlayerUI

def main():
    root = TkinterDnD.Tk()
    app = MediaPlayerUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
# This is the main entry point for the Media Player application.
# It initializes the TkinterDnD root window and starts the MediaPlayerUI.