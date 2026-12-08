import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df1 = pd.read_csv('df1',index_col=0)
df2 = pd.read_csv('df2')
df3 = pd.read_csv('df3')

df1['A'].hist(bins=30)
plt.show()

df1['A'].plot(kind='hist',bins=30)
plt.show()

df1['A'].plot.hist()
plt.show()


df2.plot.area()
plt.show()

df2.plot.bar()
plt.show()

df2.plot.bar(stacked=True)
plt.show()

df1.plot.line(y='B')
plt.show()

df1.plot.line(y='B',figsize=(12,3),lw=1)
plt.show()

df1.plot.scatter(x='A',y='B')
plt.show()

df2.plot.box()
plt.show()
