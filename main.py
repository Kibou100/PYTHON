import numpy as np


print(np.arange(2,10))
print(np.zeros(2))


print(np.arange(2,10))
print(np.linspace(2,10,5))
print(np.arange(25).reshape(5,5))
my_list=[1,2,3,4,5]
print(my_list+[2])
my_array=np.array(my_list)
print(my_array+2)


original_list=[1,2,3,4,5]
copied_list=original_list.copy()
print(copied_list)  
print(original_list)


copied_list=original_list
print(copied_list)  
print(original_list)




print(np.array(original_list))
print(np.array(copied_list))




a = np.arange(1, 5) . reshape(2, 2)
b = np.arange(4, 8) . reshape(2, 2)
print(a)
print(b)
print(a @ b)
print(a * b)
c = np.array([49,62,58,69,43,101,52])
print(c)
print(c[0:3])
c[0:3] = 0
print(c)
d = np.random.randint(1,100,10)
print(d)
print(d.min())
print(d.argmin())


import pandas as pd
print(pd.Series([1,2,3]))
subjects = ['Python', 'Chemistry', 'Mathematics']
period = [1,3,4]
print(pd.Series(data=period, index = subjects))