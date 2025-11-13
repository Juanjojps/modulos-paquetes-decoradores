from PySide6.QtWidgets import QApplication, QLabel
from PySide6.QtGui import QPixmap
import recursos_rc, sys

app = QApplication([])
p = QPixmap(':/icons/Peppa.png')
print('PIXMAP_IS_NULL:', p.isNull(), 'size=', (p.width(), p.height()))

lbl = QLabel()
if not p.isNull():
    lbl.setPixmap(p)
    lbl.setWindowTitle('Test Image')
    lbl.resize(p.width(), p.height())
else:
    lbl.setText('Pixmap is null')

lbl.show()
sys.exit(app.exec())
