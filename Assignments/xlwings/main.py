import pandas as pd
import xlwings as xw

# create an empty workbook and save it
# wb = xw.Book()
# wb.save("test1.xlsx")

# open existing workbook
wb = xw.Book("test1.xlsx")

# get sheets by index
# ws1 = wb.sheets[0]
# ws2 = wb.sheets[1]
# ws3 = wb.sheets[2]
#
# print(ws1.name)
# print(ws2.name)
# print(ws3.name)


# get sheets by name
ws1 = wb.sheets["Sheet1"]
ws2 = wb.sheets["Sheet2"]
ws3 = wb.sheets["Sheet3"]
# print(ws1.name)
# print(ws2.name)
# print(ws3.name)

# write value to cells using range method -> A1:B2
# ws1.range("A1").value = "Hello World"
# ws1.range("A1:E20").value = 100

# clear all values
# ws1.cells.clear_contents()

# write value to cells using cells method (x,y)(row,col)
# ws1.cells(1,1).value = 100
# ws1.cells(1, "B").value = 200


# write dataframes/tables using range method
# ws1.range("A1").value = [["Name", "Age"],["Joe", 30],["Doe", 32],["Alex", 40]]

# write rows using range method
# ws1.range("A1").value = [100, 200, 300, 400, 500]

# write cols using range method
# ws1.range("A1").options(transpose=True).value = [100, 200, 300, 400, 500]


# print range
# ws1.range("A1").value = [["Name", "Age"],["Joe", 30],["Doe", 32],["Alex", 40]]
# print(ws1.range("A1").value)
# print(ws1.range("A1").expand().value)


# read exel data as df using range method
# print(ws1.range("A1:C3").options(pd.DataFrame).value)
# print(ws1.range("A1").expand().options(pd.DataFrame).value)

# df = ws1.range("A1").expand().options(pd.DataFrame).value
# print(df)
# print(type(df))
# print(df.columns)
#
# ws2.range("A1").value = df

# wb2 = xw.Book("EM_ACCT_BAL_TODAY - 2024-08-06T231837.143.csv")
# ws2 = wb2.sheets["EM_ACCT_BAL_TODAY - 2024-08-06T"]
#
# df2 = ws2.range("A3").expand().options(pd.DataFrame).value
# print(df2)

# df = pd.read_csv("EM_ACCT_BAL_TODAY - 2024-08-06T231837.143.csv", header=None)
# print(df)