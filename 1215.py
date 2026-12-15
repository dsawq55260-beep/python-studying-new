#3.
import pandas as pd

s = pd.Series([10, 20, 30, 40])

print(s)

#4.
import pandas as pd

s = pd.Series([10, 20, 30, 40], index=["a", "b", "c", "d"])

print(s)
#5.
import pandas as pd

s = pd.Series({"Amy": 88, "Bob": 92, "Cathy": 79})#字典記得用大括號

print(s)


#6.
import pandas as pd

a = pd.Series([10, 20],index=["A", "B"])

print(a.to_dict())
#7.
import pandas as pd

s = pd.read_csv("data.csv")

print(s)


#8.
import pandas as pd

s = pd.Series([10, 20, 30, 40])

s.to_csv("test.csv")

print("存檔完成")


#9.
import pandas as pd

s = pd.Series([10, 20, 30, 40])

s.to_csv("test.csv", index=False)

print("存檔完成")

import pandas as pd

# 1. 先用 list 建立 Series: stock1
data = [120, 80, None, 60, 95, None, 110]
stock1 = pd.Series(data)

# 2. 加入自訂索引建立 stock2
fruits = ['Apple', 'Banana', 'Orange', 'Mango', 'Grape', 'Peach', 'Melon']
stock2 = pd.Series(data, index=fruits)

# 3. 將 stock2 轉為字典 stock3
stock3 = stock2.to_dict()

# 4. 依序輸出指定內容
print("stock1")
print(stock1)
print("\nstock2")
print(stock2)
print("\nstock3")
print(stock3)

# 輸出 Banana 的庫存值
print("\nBanana 庫存：", stock2['Banana'])

# 檢查並計算缺失值
print("\n缺失值檢查：")
print(stock2.isnull())
print("\n缺失值數量：", stock2.isnull().sum())

# 5. 將 stock2 存檔為 0520_stock1.csv
stock2.to_csv('0520_stock1.csv')


#10.
import pandas as pd

s = pd.read_csv("data.csv")

print(s.isnull().sum())

#11.
import pandas as pd

data = {

    "name": ["Amy", "Bob", "Cathy"],

    "age": [23, 25, 22],

    "score": [88, 92, 79]

}

df = pd.DataFrame(data)

print(df)


#12.
import pandas as pd

data = [

    ["Amy", 23, 88],

    ["Bob", 25, 92],

    ["Cathy", 22, 79]

]

df = pd.DataFrame(data, columns=["name", "age", "score"])

print(df)

1. pip install -r requirements.txt

安裝套件（還原環境）


2. pip install pandas C:\Users\student\Desktop\test\.venv\Scripts\pip install pandas
（紅色路徑可更換自己的專案路徑）


3.
import pandas as pd

s = pd.Series([10, 20, 30, 40])

print(s)


4.
import pandas as pd

s = pd.Series([10, 20, 30, 40], index=["a", "b", "c", "d"])

print(s)


5.
import pandas as pd

s = pd.Series({"Amy": 88, "Bob": 92, "Cathy": 79})#字典記得用大括號

print(s)


6.
import pandas as pd

a = pd.Series([10, 20],index=["A", "B"])

print(a.to_dict())


7.
import pandas as pd

s = pd.read_csv("data.csv")

print(s)


8.
import pandas as pd

s = pd.Series([10, 20, 30, 40])

s.to_csv("test.csv")

print("存檔完成")


9.
import pandas as pd

s = pd.Series([10, 20, 30, 40])

s.to_csv("test.csv", index=False)

print("存檔完成")


10.
import pandas as pd

s = pd.read_csv("data.csv")

print(s.isnull().sum())


