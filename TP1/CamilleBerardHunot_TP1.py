import sys
import json
from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
    QLabel,
    QHBoxLayout,
    QLineEdit,
)


def open_json(json_path):
    try:
        with open(json_path, encoding="utf-8") as file:
            data_load = json.load(file)
            return data_load

    except (FileNotFoundError, json.JSONDecodeError) as error:
        print(f"Error with {json_path}: {error}")
        sys.exit(1)


def info_json(json_path, data):

    path_fichier = Path(json_path)
    nom_fichier = path_fichier.name

    size_octets = path_fichier.stat().st_size 
    size_ko = round(size_octets / 1024, 2)

    try:
        element_number = len(data)
    except TypeError:
        element_number = 0

    return (nom_fichier, size_ko, element_number)




def main():

    if len(sys.argv) < 2:
        print("Error : Write json file path in argument.")
        sys.exit(1)

    json_path = sys.argv[1]
    data = open_json(json_path)
    name, size, element = info_json(json_path, data)

    app = QApplication(sys.argv)

    #///// Definition tableau
    tableau = QTableWidget() 
    headers = list(data[0].keys()) 

    tableau.setRowCount(len(data)) 
    tableau.setColumnCount(len(headers))
    tableau.setHorizontalHeaderLabels(headers) 

    #///// mise en forme

    main_window = QWidget() 
    main_window.setWindowTitle("TP1 Correction - Camille B Hunot")
    main_window.resize(800, 500) 

    main_box = QVBoxLayout()
    main_window.setLayout(main_box)

    titre = QLabel(f"Visualisation de : {name}")
    titre.setStyleSheet("font-size : 16px; font-weight: bold;")
    main_box.addWidget(titre)

    #///// recherche 

    recherche_box = QHBoxLayout()
    recherche_ligne = QLineEdit()
    recherche_ligne.setPlaceholderText("Rechercher")
    recherche_box.addWidget(recherche_ligne)
    main_box.addLayout(recherche_box) 
    recherche_ligne.textChanged.connect(recherche) #monter

    main_box.addWidget(tableau)

    #/////ajouter autres infos 

    texte_info = QLabel(
            f"Nom du fichier : {name}\ntaille : {size} ko \nQuantité : {element}")
    main_box.addWidget(texte_info)



    def recherche(texte_cherche):
        texte_recherche = texte_cherche.lower()

        for row in range(tableau.rowCount()):
            texte_true = False

            for column in range(tableau.columnCount()):
                item = tableau.item(row, column)
                if item and texte_recherche in item.text().lower():
                    texte_true = True
                    break

            tableau.setRowHidden(row, not texte_true)


    #////// Mettre les values dans nos cases 
    for row in range(len(data)):
        for column in range(len(headers)):

            row_value = data[row]
            key_variable = headers[column]
            cell_values = row_value.get(key_variable) 

            if isinstance(cell_values, (int,float)):
                values = QTableWidgetItem()
                values.setData(Qt.ItemDataRole.DisplayRole, cell_values)
                tableau.setItem(row, column, values)
            else:
                texte = "" if cell_values is None else str(cell_values)
                tableau.setItem(row, column, QTableWidgetItem(texte))

    tableau.setSortingEnabled(True)
    tableau.sortByColumn(0, Qt.SortOrder.AscendingOrder)
        
    #///// voir + fermeture de l'interface 

    main_window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()