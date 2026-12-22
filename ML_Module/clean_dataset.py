import pickle
import numpy as np
data_dict = pickle.load(open('./data.pickle', 'rb'))
expected_shape = 42
cleaned_data = []
cleaned_labels = []
valid_labels = set(range(20))
for i, (sample, label) in enumerate(zip(data_dict['data'], data_dict['labels'])):
try:
        label = int(label)
        sample = np.asarray(sample, dtype=np.float32)
        if sample.shape == (expected_shape,) and np.all(np.isfinite(sample)):
            cleaned_data.append(sample.tolist())
            cleaned_labels.append(label)
    except:
        continue
with open('data_cleaned.pickle', 'wb') as f:
    pickle.dump({'data': cleaned_data, 'labels': cleaned_labels}, f)