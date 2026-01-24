import pandas as pd #it saves time no need of extract X and Y manually
import matplotlib.pyplot as plt
df=pd.DataFrame({'a':[3,7,12],'b':[5,14,23]})
df.plot(kind='bar') #its like visulization technique
plt.show()

#plotting single col
df['a'].plot(kind='hist',bins=3,color='skyblue',rwidth=0.8)
plt.show()
