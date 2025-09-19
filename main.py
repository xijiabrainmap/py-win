import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QLabel, QPushButton


class MainView(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PySide6 MVP Application")
        self.setGeometry(100, 100, 400, 300)
        
        # Create central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        
        # Add widgets
        self.label = QLabel("Hello from PySide6 MVP!")
        self.button = QPushButton("Click me!")
        layout.addWidget(self.label)
        layout.addWidget(self.button)
        
        # Connect button signal to slot
        self.button.clicked.connect(self.on_button_clicked)
        
    def on_button_clicked(self):
        self.label.setText("Button clicked!")


def main():
    app = QApplication(sys.argv)
    window = MainView()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
