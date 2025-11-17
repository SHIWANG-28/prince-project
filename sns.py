
import matplotlib.pyplot as plt
import seaborn as sns 
import pandas as pd 
data = pd.read_csv("winequality-red.csv")
print(data.head())
sns.heatmap(data.corr(),annot=True)
plt.show()
data=data.dropna()
data['quality_binary']=data['quality'].apply(lambda x:1 if x >=5 else 0)
plt.show()
