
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
