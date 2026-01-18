
# def page_click(self):
#     clicked_button = self.sender()

#     for key, button in self.buttons.items(): #changing the page index according to the button clicked
#         if button == clicked_button:
#             self.stackedWidget.setCurrentIndex(self.page_map[key])
#             break

# def populate_table(self, results, table, header_title, type): #to populate different tables

#     table.setColumnCount(1)

#     if not results: #if there is no results
#         logger.info("No results found")

#         #hides the indexes:
#         table.verticalHeader().setVisible(False)
#         table.horizontalHeader().setVisible(False)

#         #Resizes table:
#         table.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeMode.Stretch)
#         return

#     #making sure headers are visible
#     table.verticalHeader().setVisible(True)
#     table.horizontalHeader().setVisible(True)

#     #setting the header to bold:
#     header_font = table.horizontalHeader().font()
#     header_font.setBold(True)
#     table.horizontalHeader().setFont(header_font)
#     table.setHorizontalHeaderLabels([header_title]) #sets header of table

#     #row size: changes depending on data type
#     if type == "campsite":
#         table.verticalHeader().setMaximumSectionSize(150)
#     else:
#         table.verticalHeader().setMaximumSectionSize(225)


#     table.setRowCount(len(results))  # sets row count relative to the data
#     for row, result in enumerate(results): #goes through each result and displays it

#         #Result Display:
#         item = QTableWidgetItem(result)
#         item.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable) #makes it so it isn't editable

#         item.setTextAlignment(Qt.AlignmentFlag.AlignTop) #aligns the results to the top
#         table.setWordWrap(True)

#         table.setItem(row, 0, item)


#     table.resizeRowsToContents()
#     table.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeMode.Stretch) #resizes the contents of the table to the tableWidget

# def search_submit(self): #search button functionality
#         clicked_button = self.sender()

#         #These if statements also account for "enter" being pressed in the lineEdits.
#         if clicked_button == self.pushButton_11 or clicked_button == self.lineEdit: #if you search on campsite_search
#             type = 'campsite'
#             name = self.lineEdit.text().strip() #grabs the campsite name from lineEdit
#             self.table = self.tableWidget

#             data = database_code.item_search(name, type)
#             if data: #if data is empty, doesn't change index
#                 self.stackedWidget.setCurrentIndex(1) #sets index to search w/ tableWidget to show campsite (campsite_search_2)

#         elif clicked_button == self.pushButton_29 or clicked_button == self.lineEdit_15: #if you search on campsite_search_2 (results are already shown)
#             type = 'campsite'
#             name = self.lineEdit_15.text().strip()
#             self.table = self.tableWidget
#         elif clicked_button == self.pushButton_22 or clicked_button == self.lineEdit_8: #if you search on mountain_search
#             type = 'mountain'
#             name = self.lineEdit_8.text().strip()
#             self.table = self.tableWidget_3

#             data = database_code.item_search(name, type)
#             if data:  # if data is empty, doesn't change index
#                 self.stackedWidget.setCurrentIndex(14)
#         elif clicked_button == self.pushButton_31 or clicked_button == self.lineEdit_16:
#             type = 'mountain'
#             name = self.lineEdit_16.text().strip()
#             self.table = self.tableWidget_3
#         else:
#             logger.error("Button Error")
#             return

#         if not name: #checks for blank
#             logger.error(f"No {type} name entered")
#             return

#         data = database_code.item_search(name, type) #you have to be specific when referencing functions from imported code

#         header_title = "Search Results"

#         UI_logic.populate_table(data, self.table, header_title, type)
#         if not data: UI_logic.no_results() #if data empty, runs no results popup
