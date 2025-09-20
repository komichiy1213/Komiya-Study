import pandas as pd

df = pd.read_excel("./read_file/test.xlsx", sheet_name="Sheet1")

print(df.values)
print(df.columns)
print(df.index)

du = pd.read_excel("./read_file/test.xlsx", sheet_name="Sheet1", header=0, index_col=0)
print(du.values)
print(du.columns)
print(du.index)

print(du.values[du.index == 3,du.columns == '価格'])