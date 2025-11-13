#Tarea 1
"""
from componentes import constantes 
print(constantes.PI) 
print(constantes.SALUDO)
"""
#Tarea 2
"""
import componentes 
print(componentes.constantes.SALUDO)
"""
#Tarea 3
"""
from PySide6.QtWidgets import QApplication, QMainWindow 
from componentes.etiqueta_saludo import EtiquetaSaludo 
app = QApplication([]) 
win = QMainWindow() 
win.setWindowTitle("Reutilizando un componente") 
win.setCentralWidget(EtiquetaSaludo("Hola desde mi componente")) 
win.show() 
app.exec()
"""

#Tarea 4
"""
from PySide6.QtWidgets import QApplication, QMainWindow 
from componentes.boton_saludador import BotonSaludador
app = QApplication([]) 
win = QMainWindow() 
win.setWindowTitle("Reutilizando un componente") 
win.setCentralWidget(BotonSaludador())
win.show() 
app.exec()
"""
#Tarea 5
"""
from componentes.alumno import Alumno 
a = Alumno("Ana", 8) 
print(a.nota) 
a.nota = 12 
print(a.nota)
"""
#Tarea 6
"""
from PySide6.QtWidgets import QApplication, QMainWindow 
from componentes.panel_empleados import PanelEmpleados
app = QApplication([]) 
win = QMainWindow() 
win.setWindowTitle("Reutilizando un componente") 
win.setCentralWidget(PanelEmpleados())
win.show() 
app.exec()
"""
#Tarea 7
"""
from PySide6.QtWidgets import QApplication, QMainWindow 
from componentes.basicos.boton_saludador import BotonSaludador 
from componentes.empresa.panel_empleados import PanelEmpleados

app = QApplication([]) 
win = QMainWindow() 
win.setWindowTitle("Reutilizando un componente") 
win.setCentralWidget(PanelEmpleados())
win.show() 
app.exec()
"""
#Tarea 8
"""
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QMessageBox 
from PySide6.QtCore import Slot
from componentes.basicos.boton_saludador import BotonSaludador 
from componentes.empresa.panel_empleados import PanelEmpleados 
app = QApplication([]) 
win = QMainWindow() 
cont = QWidget() 
lay = QVBoxLayout(cont)
a = BotonSaludador() 
b = PanelEmpleados() 
lay.addWidget(a) 
lay.addWidget(b) 

@Slot(str) 
def avisar(mensaje):     
    QMessageBox.information(win, "Evento", mensaje) 

a.saludado.connect(avisar) 
win.setCentralWidget(cont) 
win.show() 
app.exec()
"""
#Tarea 9

from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtGui import QIcon

# IMPORTANTE: importar el módulo generado por pyside6-rcc
import recursos_rc

def main():
    app = QApplication([]) 
    window = QMainWindow()
    window.setWindowTitle("Prueba recursos")
    window.setWindowIcon(QIcon(":/icons/Peppa.png"))
    window.show()
    return app.exec()


if __name__ == "__main__":
    import sys
    sys.exit(main())
