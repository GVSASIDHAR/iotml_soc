import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.neighbors import KNeighborsClassifier
import pickle


def generate():
    data = pd.read_csv('data.csv')
    
    X = data.iloc[:, :-1].values
    y = data.iloc[:, -1].values
    
    X = X.reshape(-1, 1)
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)
    
    ai = KNeighborsClassifier(n_neighbors=3)
    ai.fit(X_train, y_train)
    
    y_ai = ai.predict(X_test)
    print(f"Model Accuracy: {accuracy_score(y_test, y_ai):.4f}")
    
    # Corrected Pickle Saving
    with open('ai.pkl', 'wb') as file:
        pickle.dump(ai, file)
     
    print('Created ai.pkl file successfully')