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


#13.
import pandas as pd

df = pd.DataFrame({

    "name": ["Amy", "Bob", "Cathy", "David", "Evan", "Fiona"],

    "age": [20, 21, 19, 22, 20, 23],

    "score": [88, 92, 79, 85, 90, 95]

})

print(df.head()) #查看前5筆

print(df.tail()) #查看後5筆


#14.
import pandas as pd

df = pd.DataFrame({

    "name": ["Amy", "Bob", "Cathy", "David", "Evan", "Fiona"],

    "age": [20, 21, 19, 22, 20, 23],

    "score": [88, 92, 79, 85, 90, 95]

})

print(df.shape) #列與欄

print(df.columns) #欄位名稱


#15.
import pandas as pd

df = pd.DataFrame({

    "name": ["Amy", "Bob", "Cathy", "David", "Evan", "Fiona"],

    "age": [20, 21, 19, 22, 20, 23],

    "score": [88, 92, 79, 85, 90, 95]

})

print(df.describe().round(2))

import pandas as pd

# 1. 使用「字典 (Dictionary)」建立 DataFrame
data_dict = {
    'Product': ['Apple', 'Banana', 'Orange', 'Mango', 'Grape', 'Guava'],
    'Price': [30, 20, 25, 60, 45, 35],
    'Sales': [100, 150, 80, 60, 90, 54],
}
df_dict = pd.DataFrame(data_dict)

# 2. 使用「列表（子列表）(List of Lists)」建立 DataFrame
data_list = [
    ['Apple', 30, 100],
    ['Banana', 20, 150],
    ['Orange', 25, 80],
    ['Mango', 60, 60],
    ['Grape', 45, 90],
    ['Guava', 35, 54],
]
columns = ['Product', 'Price', 'Sales']
df_list = pd.DataFrame(data_list, columns=columns)

# 3. 觀察前 5 筆與後 5 筆資料
print(df_dict.head(5))
print(df_dict.tail(5))

# 4. 計算數值欄位的統計資訊並四捨五入至小數點後 2 位
stats = df_dict.describe().round(2)
print(stats)

# 5. 將統計資訊儲存為 0520_stock2.csv
stats.to_csv('0520_stock2.csv')

import pandas as pd

# 1. 使用「字典 (Dictionary)」建立 DataFrame
data_dict = {
    'Product': ['Apple', 'Banana', 'Orange', 'Mango', 'Grape', 'Guava'],
    'Price': [30, 20, 25, 60, 45, 35],
    'Sales': [100, 150, 80, 60, 90, 54],
}
df_dict = pd.DataFrame(data_dict)

# 2. 使用「列表（子列表）(List of Lists)」建立 DataFrame
data_list = [
    ['Apple', 30, 100],
    ['Banana', 20, 150],
    ['Orange', 25, 80],
    ['Mango', 60, 60],
    ['Grape', 45, 90],
    ['Guava', 35, 54],
]
columns = ['Product', 'Price', 'Sales']
df_list = pd.DataFrame(data_list, columns=columns)

# 3. 觀察前 5 筆與後 5 筆資料
print(df_dict.head(5))
print(df_dict.tail(5))

# 4. 計算數值欄位的統計資訊並四捨五入至小數點後 2 位
stats = df_dict.describe().round(2)
print(stats)

# 5. 將統計資訊儲存為 0520_stock2.csv
stats.to_csv('0520_stock2.csv')
