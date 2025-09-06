import openpyxl

wb = openpyxl.load_workbook("./Dummy.xlsx")
row = wb.active.iter_rows()

for i in row:
    print(i[0].value,i[1].value,i[2].value,sep=" ")