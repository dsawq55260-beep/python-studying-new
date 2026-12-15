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

