import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
df = pd.read_csv('Churn_Modelling.csv')
print("First 5 slows:")
print(df.head())
print("\nDataset Information:")
df.info()
print("\nStatistical Description:")
print(df.describe())
print("\nDataset Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())
print("\nClass Distribution:")
print(df['Exited'].value_counts())
lb = LabelEncoder()
df['Geography'] = lb.fit_transform(df['Geography'])
df['Gender'] = lb.fit_transform(df['Gender'])
print("\nDataset After Label Encoding:")
print(df.head())
df = df.drop(['RowNumber', 'CustomerId', 'Surname'], axis=1)
print("\nShape After Feature Selection:", df.shape)
y = df.pop('Exited')
X = df
print("\nFeatures Shape:", X.shape)
print("Target Shape:", y.shape)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0
)
print("\nTraining Features:", X_train.shape)
print("Testing Features:", X_test.shape)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
Y_test = scaler.transform(X_test)
print("Scaled training Data:")
print(X_train)
print("Scaled Testing Data:")
print(X_train)
print("Preprocessing Completed Successfully")