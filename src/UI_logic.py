import sys
import os
import logging
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtCore import QTime, QDate, QUrl
from PyQt6.QtGui import QPixmap, QIcon
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QMainWindow, QApplication, QTableWidgetItem, QMessageBox, QLabel
from UI_design import Ui_MainWindow
import database_code

logger = logging.getLogger(__name__)

""" Set Icons:
...
"""
def set_icons(labels, icon_dir): #putting the labels/icons in a dictionary makes them easy to loop over, reducing repeated code
    for label, icon_name in labels.items():
        icon_path = os.path.join(icon_dir, icon_name) #finds the icon path
        if os.path.exists(icon_path): #makes sure it found the right path
            label.setPixmap(QPixmap(icon_path))
        else:
            logger.warning(f"Icon '{icon_name}' not found at {icon_path}.")


# Used in page_click function to map buttons to different pages
page_map = {
    "campsite_search": 0,
    "campsite_display": 13,
    "campsite_create": 3,
    "campsite_delete": 4,
    "campsite_modify": 2,

    "mountain_search": 9,
    "mountain_display": 10,
    "mountain_create": 12,
    "mountain_delete": 8,
    "mountain_modify": 6,

    "campsite_statistics": 11,
    "mountain_statistics": 5,
    "map_page": 7,

    # campsite_search_2 = 1,
    # mountain_search_2 = 14,
}

""" Page Click:
...
"""
#Sidebar button clicking functionality:
def page_click(clicked_button, buttons, stackedWidget):
    for key, button in buttons.items(): #changing the page index according to the button clicked
        if button == clicked_button:
            stackedWidget.setCurrentIndex(page_map[key])
            break


#displaying info functions:
""" Search Submit:
...
"""
"""
def search_submit(self): #search button functionality
    clicked_button = self.sender()

    #These if statements also account for "enter" being pressed in the lineEdits.
    if clicked_button == self.pushButton_11 or clicked_button == self.lineEdit: #if you search on campsite_search
        type = 'campsite'
        name = self.lineEdit.text().strip() #grabs the campsite name from lineEdit
        self.table = self.tableWidget

        data = database_code.item_search(name, type)
        if data: #if data is empty, doesn't change index
            self.stackedWidget.setCurrentIndex(1) #sets index to search w/ tableWidget to show campsite (campsite_search_2)

    elif clicked_button == self.pushButton_29 or clicked_button == self.lineEdit_15: #if you search on campsite_search_2 (results are already shown)
        type = 'campsite'
        name = self.lineEdit_15.text().strip()
        self.table = self.tableWidget
    elif clicked_button == self.pushButton_22 or clicked_button == self.lineEdit_8: #if you search on mountain_search
        type = 'mountain'
        name = self.lineEdit_8.text().strip()
        self.table = self.tableWidget_3

        data = database_code.item_search(name, type)
        if data:  # if data is empty, doesn't change index
            self.stackedWidget.setCurrentIndex(14)
    elif clicked_button == self.pushButton_31 or clicked_button == self.lineEdit_16:
        type = 'mountain'
        name = self.lineEdit_16.text().strip()
        self.table = self.tableWidget_3
    else:
        logger.error("Button Error")
        return

    if not name: #checks for blank
        logger.error(f"No {type} name entered")
        return

    data = database_code.item_search(name, type) #you have to be specific when referencing functions from imported code

    header_title = "Search Results"

    self.populate_table(data, self.table, header_title, type)
    if not data: self.no_results() #if data empty, runs no results popup


def search_campsite_submit(clicked_button, lineEdit, lineEdit_15, tableWidget, stackedWidget):
    if clicked_button == pushButton_11 or clicked_button == lineEdit: #if you search on campsite_search
        type = 'campsite'
        name = lineEdit.text().strip() #grabs the campsite name from lineEdit
        table = tableWidget

        data = database_code.item_search(name, type)
        if data: #if data is empty, doesn't change index
            stackedWidget.setCurrentIndex(1) #sets index to search w/ tableWidget to show campsite (campsite_search_2)
    elif clicked_button == pushButton_29 or clicked_button == lineEdit_15: #if you search on campsite_search_2 (results are already shown)
        type = 'campsite'
        name = lineEdit_15.text().strip()
        table = tableWidget
    else:
        logger.error("Button Error")
        return

    if not name: #checks for blank
        logger.error(f"No {type} name entered")
        return

    data = database_code.item_search(name, type) #you have to be specific when referencing functions from imported code

    header_title = "Search Results"

    populate_table(data, table, header_title, type)
    if not data: no_results() #if data empty, runs no results popup
"""

def populate_table(results, table, header_title, type): #to populate different tables
    table.setColumnCount(1)

    if not results: #if there is no results
        logger.info("No results found")
        #hides the indexes:
        table.verticalHeader().setVisible(False)
        table.horizontalHeader().setVisible(False)
        #Resizes table:
        table.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeMode.Stretch)
        return

    #making sure headers are visible
    table.verticalHeader().setVisible(True)
    table.horizontalHeader().setVisible(True)

    #setting the header to bold:
    header_font = table.horizontalHeader().font()
    header_font.setBold(True)
    table.horizontalHeader().setFont(header_font)
    table.setHorizontalHeaderLabels([header_title]) #sets header of table

    #row size: changes depending on data type
    if type == "campsite":
        table.verticalHeader().setMaximumSectionSize(150)
    else:
        table.verticalHeader().setMaximumSectionSize(225)

    table.setRowCount(len(results))  # sets row count relative to the data
    for row, result in enumerate(results): #goes through each result and displays it
        #Result Display:
        item = QTableWidgetItem(result)
        item.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable) #makes it so it isn't editable

        item.setTextAlignment(Qt.AlignmentFlag.AlignTop) #aligns the results to the top
        table.setWordWrap(True)

        table.setItem(row, 0, item)

    table.resizeRowsToContents()
    table.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeMode.Stretch) #resizes the contents of the table to the tableWidget

    
"""
def display_data(self):
    clicked_button = self.sender()

    if clicked_button == self.pushButton_13: #so if its campsite display:
        type = 'campsite'
        column = self.comboBox_5.currentText().strip().lower()
        order = self.comboBox_4.currentText().strip()
        value = self.lineEdit_5.text().strip()
        table = self.tableWidget_2
    else: #if its mountain display
        type = 'mountain'

        column = self.comboBox_6.currentText().strip().lower()
        if column == "time taken":
            column = "time" #sort_and_filter only takes "time"

        order = self.comboBox_7.currentText().strip()
        value = self.lineEdit_6.text().strip()
        table = self.tableWidget_4


    data = CampingDatabase_SQLite.sort_and_filter(column, value, order, type)

    header_title = "Search Results"

    self.populate_table(data, table, header_title, type) #populates display tableWidget
    if not data: self.no_results() #if data is empty, runs no results popup

def no_results(self): #no results pop-up
    pop = QMessageBox(self)
    pop.setText("No results found")
    pop.setWindowTitle("No Results")
    pop.setIcon(QMessageBox.Icon.Information)
    pop.exec()

def reset_clicked_display(self): #reset for display
    clicked_button = self.sender()

    if clicked_button == self.pushButton_20:
        self.clear_display_campsite()
    elif clicked_button == self.pushButton_23:
        self.clear_display_mountain()

#creating items functions:
def campsite_create_submit(self): #when submit is clicked on the create campsite page
    #grabs the info from the page:
    name = self.lineEdit_2.text().strip()
    state = self.comboBox.currentText().strip()
    rating = float(self.horizontalSlider.value())
    description = self.textEdit.toPlainText()
    URL = self.lineEdit_6.text().strip()
    longitude = self.lineEdit_20.text().strip()
    latitude = self.lineEdit_19.text().strip()

    info = [name, state, rating, description, URL, longitude, latitude] #puts all info into 1 variable

    done = CampingDatabase_SQLite.create_item('campsite',info)

    if done: #checks if it success
        self.notification("Campsite Created") #success notification

def mountain_create_submit(self):
    #grabs the info from the page
    name = self.lineEdit_11.text().strip()
    state = self.comboBox_3.currentText().strip()
    rating = float(self.horizontalSlider_2.value())
    elevation = self.lineEdit_12.text().strip()
    ascension = self.lineEdit_13.text().strip()
    time = self.timeEdit.time().toString("HH:mm")
    description = self.textEdit_2.toPlainText()
    date = self.dateEdit.date().toString("yyyy-MM-dd")
    URL = self.lineEdit_10.text().strip()
    longitude = self.lineEdit_22.text().strip()
    latitude = self.lineEdit_21.text().strip()

    info = [name, state, rating, elevation, ascension, time, description, date, URL, longitude, latitude] #puts all info into 1 variable

    done = CampingDatabase_SQLite.create_item('mountain',info)

    if done:
        self.notification("Mountain Created") #success notification

def update_rating_label(self, value): #updates label next to slider
    slider = self.sender()

    if slider in self.slider_label_map:
        label = self.slider_label_map[slider]
        label.setText(f"{value:.2f}") #changes it to 2 decimal places

def reset_clicked_create(self): #this is for create reset
    clicked_button = self.sender()

    #clears inputs
    if clicked_button == self.pushButton_17: #if on campsite create
        self.clear_create_campsite()
    elif clicked_button == self.pushButton_26: #if on mountain create
        self.clear_create_mountain()
    else:
        pass


#deleting item functions:
def delete_clicked(self):
    clicked_button = self.sender()

    if clicked_button == self.pushButton_18 or clicked_button == self.lineEdit_3: #if campsite delete was clicked/enter pressed
        type = 'campsite'
        name = self.lineEdit_3.text().strip()
    else: #if mountain delete was clicked/enter pressed
        type = 'mountain'
        name = self.lineEdit_14.text().strip()

    delete = self.delete_confirm(type, name)
    if delete: #if confirmed, delete happens
        done = CampingDatabase_SQLite.remove_item(name, type)
        if done: self.notification(f"{type.title()}: {name} deleted") #success notification


def delete_confirm(self, type, name): #confirm delete pop-up
    #setting visuals:
    pop = QMessageBox(self)
    pop.setText(f"Are you sure you want to delete {type}: {name}?")
    pop.setWindowTitle("Confirm Delete")
    pop.setIcon(QMessageBox.Icon.Warning)

    pop.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.Cancel) #sets the buttons

    clicked_button = pop.exec() #checks which button was clicked

    if clicked_button == QMessageBox.StandardButton.Yes: #if yes selected, delete continues
        return True
    else: #if not then delete stops.
        return False

#modifying item functions:
def modify_clicked(self):
    clicked_button = self.sender()

    if clicked_button == self.pushButton_21: #if campsite modify was clicked
        type = 'campsite'
        name = self.lineEdit_7.text().strip()
        column = self.comboBox_2.currentText().strip().lower()
        new_value = self.lineEdit_4.text().strip()
    else: #if mountain modify was clicked
        type = 'mountain'
        name = self.lineEdit_17.text().strip()
        column = self.comboBox_11.currentText().strip().lower()
        if column == "time taken":
            column = "time" #replace_info function only takes time
        new_value = self.lineEdit_18.text().strip()

    modify = CampingDatabase_SQLite.replace_info(name, type, column, new_value)
    if modify: #to check if edit worked or not
        self.notification(f"{type.capitalize()} {name}: {column.capitalize()} has been updated to {new_value}")


#stat functions:
def statistics(self, index):
    if index == 11:
        type = 'campsite'
        table = self.tableWidget_5
    elif index == 5:
        type = 'mountain'
        table = self.tableWidget_6
    else:
        return

    state_total, total, formatted_text, average_ascension, average_elevation = CampingDatabase_SQLite.statistics(type)

    header_title = f"{type.title()}s by State"

    if type == 'campsite':
        #updating info:
        self.label_60.setText(str(total)) #label displaying camp total
        self.label_61.setText(str(state_total)) #label displaying total states
        self.populate_table(formatted_text, table, header_title, type) #adds data to table
    elif type == 'mountain':
        #updating info
        self.label_64.setText(str(total))
        self.label_68.setText(str(state_total))
        self.label_72.setText(str(average_ascension))
        self.label_70.setText(str(average_elevation))
        #need to add elevation average
        self.populate_table(formatted_text, table, header_title, type)


#map page functions:
def load_main_map(self, index):
    if index == 7:
        if not hasattr(self, "main_web_view"): #checks if main_web_view already exists
            self.main_web_view = QWebEngineView()
            self.gridLayout_17.addWidget(self.main_web_view)

        time.sleep(1)

        CampingDatabase_SQLite.make_main_map()
        file_url = QUrl(f"http://localhost:{PORT}/main_map.html")
        logger.info(f"Loading map from {file_url}")
        self.main_web_view.load(file_url)


def notification(self, message):
    label = QLabel(message)
    label.setStyleSheet("fontsize: 14; font-weight: bold;")
    label.setAlignment(Qt.AlignmentFlag.AlignCenter)

    self.statusBar().clearMessage()
    self.statusBar().addWidget(label, 1)

    QTimer.singleShot(3000, lambda: self.statusBar().removeWidget(label))

#page reset function:
def page_reset(self, index):
    #some of these have functions cause the code is used multiple times others don't
    if index == 0: #campsite search 1
        self.lineEdit.clear()
    elif index == 1: #campsite search 2
        self.lineEdit_15.clear()
        #clearing tableWidget:
        self.tableWidget.clear()
        self.tableWidget.setRowCount(0)
        self.tableWidget.setColumnCount(0)
    elif index == 13: #campsite display
        self.clear_display_campsite()
    elif index == 3: #campsite create
        self.clear_create_campsite()
    elif index == 4: #campsite delete
        self.lineEdit_3.clear()
    elif index == 2: #campsite modify
        self.lineEdit_7.clear()
        self.comboBox_2.setCurrentIndex(0)
        self.lineEdit_4.clear()
    elif index == 9: #mountain search
        self.lineEdit_8.clear()
    elif index == 14: #mountain search 2
        self.lineEdit_16.clear()
        #clearing tableWidget
        self.tableWidget_3.clear()
        self.tableWidget_3.setRowCount(0)
        self.tableWidget_3.setColumnCount(0)
    elif index == 10: #mountain display
        self.clear_display_mountain()
    elif index == 12: #mountain create
        self.clear_create_mountain()
    elif index == 8: #mountain delete
        self.lineEdit_14.clear()
    elif index == 6: #mountain modify
        self.lineEdit_17.clear()
        self.comboBox_11.setCurrentIndex(0)
        self.lineEdit_18.clear()
    else:
        pass

#clearing functions:
def clear_display_campsite(self):
    # clearing inputs:
    self.comboBox_5.setCurrentIndex(0)
    self.comboBox_4.setCurrentIndex(0)
    self.lineEdit_5.clear()
    # clearing tableWidget:
    self.tableWidget_2.clear()
    self.tableWidget_2.setRowCount(0)
    self.tableWidget_2.setColumnCount(0)
def clear_display_mountain(self):
    # clearing inputs:
    self.comboBox_6.setCurrentIndex(0)
    self.comboBox_7.setCurrentIndex(0)
    self.lineEdit_9.clear()
    # clearing tableWidget:
    self.tableWidget_4.clear()
    self.tableWidget_4.setRowCount(0)
    self.tableWidget_4.setColumnCount(0)
def clear_create_campsite(self):
    self.lineEdit_2.clear()
    self.comboBox.setCurrentIndex(0)
    self.horizontalSlider.setValue(1)
    self.textEdit.clear()
    self.lineEdit_6.clear()
    self.lineEdit_19.clear()
    self.lineEdit_20.clear()
def clear_create_mountain(self):
    self.lineEdit_11.clear()
    self.comboBox_3.setCurrentIndex(0)
    self.horizontalSlider_2.setValue(1)
    self.lineEdit_12.clear()
    self.lineEdit_13.clear()
    self.timeEdit.setTime(QTime(0, 0))  # resets time to 00:00
    self.textEdit_2.clear()
    self.dateEdit.setDate(QDate(2000, 1, 1))  # resets to default
    self.lineEdit_10.clear()
    self.lineEdit_21.clear()
    self.lineEdit_22.clear()

"""