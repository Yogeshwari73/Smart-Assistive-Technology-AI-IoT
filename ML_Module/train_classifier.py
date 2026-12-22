import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
data_dict = pickle.load(open('./data_cleaned.pickle', 'rb'))
data = np.asarray(data_dict['data'], dtype=np.float32)
labels = np.asarray(data_dict['labels'], dtype=np.int32)
x_train, x_test, y_train, y_test = train_test_split(
    data, labels, test_size=0.2, stratify=labels
)
model = RandomForestClassifier(n_estimators=100)
model.fit(x_train, y_train)
y_predict = model.predict(x_test)
score = accuracy_score(y_predict, y_test)
print(f'Accuracy: {score * 100:.2f}%')
with open('model.p', 'wb') as f:
    pickle.dump({'model': model}, f)
