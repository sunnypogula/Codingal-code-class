import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read("Churn_Modelling.csv")
print(df.head())
df.info()
print(df.describe())
print("Dataset Shape:",df.shape)
print("Numerical Features:",len(df.select_dtypes(include=np.number).columns))
print("Categorical Feature:",len(df.select_dtpes(include='object').columns))
print("Null values:",df.isnull().sum())
from sklearn.preprocessing import LabelEncoder
lb = LabelEncoder()
df['Geogorical'] = lb.fit_transform(df['geography'])
df['gender'] = lb.fit_transform(df['gender'])
print(df)
df = df.drop(['Rownumber','CustormedId','Surname'],axis=1)
print(df.shape)
y = df.pop('Exited')
x = df
print(x.shape)
print(y.shape)
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test =  train_test_split(
    x,y,test_size=0.2, random_state=0
)
from sklearn.preprocessing import StandardScaler
sc = StandardScaler()
x_train = sc.fit_transform(x_train)
x_test = sc.transform(x_test)
print(x_train)
import keras
from keras.models import Sequential
from keras.layers import Dense
from keras.layers import LeakyReLU, PReLU, ELU
from keras.layers import Dropout
classifier = Sequential()
classifier.add(Dense(units=6, kernel_initializer='he_uniform',
                     activation='relu', input_dim=10))
classifier.add(Dense(units=6, kernel_initializer='he_uniform',
                     activation='relu'))
classifier.add(Dense(units=1, kernel_initializer='glorot_uniform',
                     activation='sigmoid'))
classifier.compile(
    optimizer='Adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)
model_history = classifier.fit(
    x_train, y_train,
    batch_size=10,
    epochs=100
)
classifier.summary()
y_pred = classifier.predict(x_test)
print(y_pred)
y_pred = (y_pred > 0.5)
print(y_pred)
from sklearn.metrics import confusion_matrix
cm = confusion_matrix(y_test, y_pred)
print(cm)
from sklearn.metrics import accuracy_score
score = accuracy_score(y_test, y_pred)
print('Accuracy:', score)