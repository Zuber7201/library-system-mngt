from openpyxl import Workbook, load_workbook
import os

def load_or_create(file, headers):
    if not os.path.exists(file):
        wb = Workbook()
        sheet = wb.active
        sheet.append(headers)
        wb.save(file)
    return load_workbook(file)