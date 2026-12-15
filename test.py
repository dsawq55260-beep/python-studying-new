1.

import numpy as np

a = np.array([1, 2, 3])

print(a.shape)


2.
import numpy as np

b = np.array([[1, 2, 3],

        [4, 5, 6]])

print(b.shape)



3.

import numpy as np

c = np.array([[[1, 2],

               [3, 4]]])

print(c.shape)


4.
import numpy as np

c = np.array([[[1, 2],[3,4]],

    [[5, 6],[7, 8]]])

print(c.shape)


5.
import numpy as np

sales = np.array([

    [100, 120, 90],

    [110, 130, 95],

    [105, 125, 100]

])

print("每天銷售:", sales.sum(axis=1))

print("每商品銷售:", sales.sum(axis=0))

print("總銷售:", sales.sum())


6.
import numpy as np

a = np.array([10, 20, 30, 40, 50])

print(a[0])


7.
import numpy as np

a = np.array([10, 20, 30, 40, 50])

print(a[0:4:2])


8.
import numpy as np

a = np.array([

[10, 20, 30],

[40, 50, 60],

[70, 80, 90]

])

print(a[1])

print(a[:,2])

print(a[0,:])


9.
import numpy as np

a = np.array([10, 50, 30])

print(np.argmax(a))

print(np.argmin(a))


10.
import numpy as np

a = np.array(["A", "B", "C"])

b = np.array([10, 20, 30])

c = np.argmax(b) #2

d = np.argmin(b) #0

print("最大的品項:",a[c])

print("最小的品項:",a[d])

import pandas as pd

# 1. 讀取 CSV 檔案
df = pd.read_csv('Grocery_Inventory_and_Sales_Dataset.csv')

# 2. 資料清理：將 Unit_Price 裡的 '$' 符號去除並轉換為數值 (float)
df['Unit_Price_Clean'] = (
    df['Unit_Price']
    .astype(str)
    .str.replace('$', '', regex=False)
    .str.replace(',', '', regex=False)
    .str.strip()
)
df['Unit_Price_Clean'] = pd.to_numeric(df['Unit_Price_Clean'], errors='coerce')

# ---------------------------------------------------------
# 任務 1：計算每個商品的總庫存價值 (Stock_Quantity * Unit_Price)
# ---------------------------------------------------------
df['Total_Inventory_Value'] = (
    df['Stock_Quantity'] * df['Unit_Price_Clean']
).round(2)

# ---------------------------------------------------------
# 任務 2（順序提前）：先計算 9 折後的收入，確保 df 已經包含所有新欄位
# ---------------------------------------------------------
df['Discounted_Revenue_90%'] = (
    df['Sales_Volume'] * df['Unit_Price_Clean'] * 0.9
).round(2)

# ---------------------------------------------------------
# 任務 3：找出最暢銷商品 (此時 df 已包含所有計算欄位)
# ---------------------------------------------------------
max_sales = df['Sales_Volume'].max()
best_selling_products = df[df['Sales_Volume'] == max_sales]

top5_selling = df.sort_values(by='Sales_Volume', ascending=False).head(5)

# ---------------------------------------------------------
# 顯示計算結果
# ---------------------------------------------------------
print('=== 1. 每個商品的總庫存價值與 9 折後收入（顯示前 10 筆）===')
cols_to_show = [
    'Product_ID',
    'Product_Name',
    'Stock_Quantity',
    'Sales_Volume',
    'Unit_Price_Clean',
    'Total_Inventory_Value',
    'Discounted_Revenue_90%',
]
print(df[cols_to_show].head(10))

print('\n=== 2. 最暢銷商品（銷售量最高）===')
print(
    best_selling_products[[
        'Product_ID',
        'Product_Name',
        'Sales_Volume',
        'Unit_Price_Clean',
        'Discounted_Revenue_90%',
    ]]
)

print('\n=== 暢銷排行榜 Top 5 ===')
print(
    top5_selling[[
        'Product_ID',
        'Product_Name',
        'Sales_Volume',
        'Discounted_Revenue_90%',
    ]]
)

print(
    '\n=== 3. 所有商品 9 折後的總收入加總：$',
    df['Discounted_Revenue_90%'].sum().round(2),
)

