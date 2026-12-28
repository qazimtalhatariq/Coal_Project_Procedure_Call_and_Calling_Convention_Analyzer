import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
os.chdir(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from features import extract_all
from rules import analyze_function
from parser import parse_assembly

import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib

data = extract_all()

X, y, names = [], [], []
for item in data:
    fname = item['file']
    fname_short = fname.split('/')[-1]
    func = item['function']

    funcs = parse_assembly(fname)
    violations = analyze_function(func, funcs[func])
    label = 1 if violations else 0

    features = [v for k, v in item.items()
                if k not in ('function', 'file') and isinstance(v, (int, float))]

    X.append(features)
    y.append(label)
    names.append(f"{fname_short}:{func}")

feature_names = [k for k in data[0].keys() if k not in ('function', 'file')]
print(f"\nTotal samples: {len(X)}")

# Train/Test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"Train samples: {len(X_train)}, Test samples: {len(X_test)}")

model = DecisionTreeClassifier(max_depth=4, random_state=42)
model.fit(X_train, y_train)

# Evaluation
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"\nTest Accuracy: {acc*100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# Save model
model_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'model.pkl')
joblib.dump(model, model_path)
print(f"\nModel saved to {model_path}")

print("\n=== Feature Importance ===")
for fname, imp in zip(feature_names, model.feature_importances_):
    print(f"  {fname:25s}: {imp:.3f}")
