import sys
from PyQt6.QtWidgets import QApplication
from Interfaz.interfazImportarActualizacion import PantallaImportadorBodega

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = PantallaImportadorBodega()
    sys.exit(app.exec())
