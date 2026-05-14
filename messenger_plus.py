import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, 
                             QWidget, QSystemTrayIcon, QMenu)
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtCore import QUrl
from PyQt6.QtGui import QAction, QIcon

class MessengerPlus(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("Messenger Plus")
        self.setGeometry(100, 100, 1100, 800)

        # Web Browser Setup
        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl("https://www.messenger.com/"))
        
        layout = QVBoxLayout()
        layout.addWidget(self.browser)
        
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        # --- SYSTEM TRAY SETUP ---
        self.tray_icon = QSystemTrayIcon(self)
        # You need an icon file (e.g., icon.png) in the same folder
        # For now, we use a standard theme icon from Linux Mint
        self.tray_icon.setIcon(QIcon.fromTheme("mail-message-new"))
        
        # Tray Menu
        tray_menu = QMenu()
        show_action = QAction("Show", self)
        quit_action = QAction("Exit", self)
        
        show_action.triggered.connect(self.show)
        quit_action.triggered.connect(app.quit)
        
        tray_menu.addAction(show_action)
        tray_menu.addAction(quit_action)
        
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.show()

    # Override close event to hide instead of exit
    def closeEvent(self, event):
        if self.tray_icon.isVisible():
            self.hide()
            event.ignore()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    # Set this so the app doesn't close when the window is hidden
    app.setQuitOnLastWindowClosed(False)
    
    window = MessengerPlus()
    window.show()
    sys.exit(app.exec())