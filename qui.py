from pathlib import Path
from PyQt6.QtWidgets import QApplication, QPushButton, QFileDialog, QMessageBox
from main import pack

def choose_folder():
    folder = QFileDialog.getExistingDirectory()
    if not folder:
        return
    pack(Path(folder))
    QMessageBox.information(button, "Готово", "Создан result.zip")

app = QApplication([])
button = QPushButton("Выбрать папку и упаковать")
button.clicked.connect(choose_folder)
button.show()
app.exec()