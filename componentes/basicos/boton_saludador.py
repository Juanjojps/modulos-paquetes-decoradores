from PySide6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout
from PySide6.QtCore import Slot, Signal


class BotonSaludador(QWidget):
    """Componente simple: etiqueta + botón que emite la señal `saludado(str)`.

    Señal: `saludado` con un mensaje cuando se pulsa el botón.
    """

    saludado = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.lbl = QLabel("Pulsa el botón para saludar")
        self.btn = QPushButton("Saludar")

        layout = QVBoxLayout(self)
        layout.addWidget(self.lbl)
        layout.addWidget(self.btn)

        self.btn.clicked.connect(self.on_saludar)

    @Slot()
    def on_saludar(self):
        self.lbl.setText("¡Hola! Señal recibida 🙂")
        self.saludado.emit("Saludé correctamente")