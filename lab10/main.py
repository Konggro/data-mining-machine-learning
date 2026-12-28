import pandas as pd
from sklearn.preprocessing import MinMaxScaler

df = pd.read_csv("diabetes.csv")

print("Өгөгдлийн эхний 5 бичлэг:")
print(df.head())

print("\nБүх баганын статистик утгууд:")
print(df.describe())

print("\nДутуу утга (Missing values) шалгах:")
missing = df.isnull().sum()
print(missing)
print(f"\nНийт дутуу утгын тоо: {missing.sum()}")
if missing.sum() == 0:
    print("Дутуу утга байхгүй байна.")
else:
    print("Дутуу утга байна!")

# ── 1. Correlation matrix ──────────────────────────────────────
print("\nCorrelation matrix (Outcome-тай харьцуулсан):")
corr = pd.Series(df.corr(numeric_only=True)["Outcome"].drop("Outcome").abs())
ascending: bool = False
corr = corr.sort_values(ascending=ascending)
print(corr)

top5_features = corr.head(5).index.tolist()
print(f"\nХамгийн их хамааралтай 5 атрибут: {top5_features}")

# ── 2. Нормчлал (MinMax Scaling) ───────────────────────────────
features_to_scale = top5_features + ["Outcome"]
scaler = MinMaxScaler()
df_scaled = df[features_to_scale].copy()
df_scaled[top5_features] = scaler.fit_transform(df_scaled[top5_features])

print("\nНормчилсний дараах эхний 5 бичлэг:")
print(df_scaled.head())

# ── 3. Outlier шалгах ба устгах (зөвхөн Glucose) ──────────────
outlier_col = top5_features[0]
print(f"\nOutlier шалгах багана: '{outlier_col}'")

# IQR аргаар outlier тодорхойлох (нормчилсон өгөгдөл дээр)
col_series: pd.Series = pd.Series(df_scaled[outlier_col])
Q1 = col_series.quantile(0.25)
Q3 = col_series.quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df_scaled[(df_scaled[outlier_col] < lower) | (df_scaled[outlier_col] > upper)]
print(f"Outlier тоо: {len(outliers)}")
print(f"IQR хязгаар: [{lower:.4f}, {upper:.4f}]")

df_cleaned = df_scaled[(df_scaled[outlier_col] >= lower) & (df_scaled[outlier_col] <= upper)]
print(f"\nОутлайер устгахаас өмнөх өгөгдлийн хэмжээ: {len(df_scaled)}")
print(f"Оутлайер устгасны дараах өгөгдлийн хэмжээ: {len(df_cleaned)}")
print(f"Устгагдсан бичлэг: {len(df_scaled) - len(df_cleaned)}")

# ── 4. X (predictor) ба Y (target) хуваах ─────────────────────
from sklearn.model_selection import train_test_split

X = pd.DataFrame(df_cleaned[top5_features])
Y = df_cleaned["Outcome"]

print("\nУрьдчилан таамаглагч (X) баганууд:", X.columns.tolist())
print(f"X хэмжээ: {X.shape}")
print(f"Y хэмжээ: {Y.shape}")

# ── 5. Train / Test хуваалт (80% / 20%) ───────────────────────
splits = train_test_split(X, Y, test_size=0.2, random_state=42)
X_train = pd.DataFrame(splits[0])
X_test  = pd.DataFrame(splits[1])
Y_train = pd.Series(splits[2])
Y_test  = pd.Series(splits[3])

print(f"\nСургалтын багц (train): X={X_train.shape}, Y={Y_train.shape}")
print(f"Тестийн багц  (test) : X={X_test.shape},  Y={Y_test.shape}")

# ── 6. Шугаман бус SVM (RBF kernel) ───────────────────────────
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt  # type: ignore[import-untyped]

C_values = [50, 10, 1.0, 0.1, 0.01]
svm_train_acc = []
svm_test_acc  = []

for c in C_values:
    clf = SVC(C=c, kernel='rbf', gamma='auto')
    clf.fit(X_train, Y_train)
    svm_train_acc.append(accuracy_score(Y_train, clf.predict(X_train)))
    svm_test_acc.append(accuracy_score(Y_test,  clf.predict(X_test)))

print("\nC утга бүрийн үр дүн:")
print(f"{'C':>8}  {'Train Acc':>10}  {'Test Acc':>10}")
for c, tr, te in zip(C_values, svm_train_acc, svm_test_acc):
    print(f"{c:>8}  {tr:>10.4f}  {te:>10.4f}")

best_idx = svm_test_acc.index(max(svm_test_acc))
best_C   = C_values[best_idx]
print(f"\nХамгийн сайн C = {best_C}  (Test Accuracy = {svm_test_acc[best_idx]:.4f})")

# Accuracy график
plt.figure(figsize=(8, 4))
plt.plot(C_values, svm_train_acc, 'ro-', label='Training Accuracy')
plt.plot(C_values, svm_test_acc,  'bv--', label='Test Accuracy')
plt.legend()
plt.xlabel('C')
plt.xscale('log')
plt.ylabel('Accuracy')
plt.title('SVM (RBF kernel) — C vs Accuracy')
plt.tight_layout()
plt.savefig("svm_accuracy.png", dpi=150)
plt.close()

# Confusion matrix (хамгийн сайн C-ийн хувьд)
best_clf = SVC(C=best_C, kernel='rbf', gamma='auto')
best_clf.fit(X_train, Y_train)
Y_pred_best = best_clf.predict(X_test)

cm = confusion_matrix(Y_test, Y_pred_best)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=["No Diabetes", "Diabetes"])
fig, ax = plt.subplots(figsize=(5, 4))
disp.plot(ax=ax, colorbar=False, cmap='Blues')
ax.set_title(f"Confusion Matrix (C={best_C}, RBF kernel)")
plt.tight_layout()
plt.savefig("svm_confusion_matrix.png", dpi=150)
plt.close()
print("Confusion matrix хадгалагдлаа: svm_confusion_matrix.png")

# ── 7. K-Nearest Neighbor (k = 1..20) ─────────────────────────
from sklearn.neighbors import KNeighborsClassifier

k_values    = list(range(1, 21))
knn_train_acc = []
knn_test_acc  = []

for k in k_values:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train, Y_train)
    knn_train_acc.append(accuracy_score(Y_train, knn.predict(X_train)))
    knn_test_acc.append(accuracy_score(Y_test,  knn.predict(X_test)))

print("\nk утга бүрийн үр дүн:")
print(f"{'k':>4}  {'Train Acc':>10}  {'Test Acc':>10}")
for k, tr, te in zip(k_values, knn_train_acc, knn_test_acc):
    print(f"{k:>4}  {tr:>10.4f}  {te:>10.4f}")

best_k_idx = knn_test_acc.index(max(knn_test_acc))
best_k     = k_values[best_k_idx]
print(f"\nХамгийн сайн k = {best_k}  (Test Accuracy = {knn_test_acc[best_k_idx]:.4f})")

# k vs Accuracy график
plt.figure(figsize=(8, 4))
plt.plot(k_values, knn_train_acc, 'ro-', label='Training Accuracy')
plt.plot(k_values, knn_test_acc,  'bv--', label='Test Accuracy')
plt.legend()
plt.xlabel('k (хөршийн тоо)')
plt.ylabel('Accuracy')
plt.title('KNN — k vs Accuracy')
plt.xticks(k_values)
plt.tight_layout()
plt.savefig("knn_accuracy.png", dpi=150)
plt.close()
print("График хадгалагдлаа: knn_accuracy.png")

# ── 8. Ensemble methods ────────────────────────────────────────
from sklearn.ensemble import RandomForestClassifier, BaggingClassifier, AdaBoostClassifier
from sklearn.tree import DecisionTreeClassifier

results: dict[str, float] = {}

# 8a. Random Forest (үндсэн загвар: Decision Tree)
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, Y_train)
results["Random Forest"] = accuracy_score(Y_test, rf.predict(X_test))

# 8b. Bagging (үндсэн загвар: KNN, k=9)
knn_base = KNeighborsClassifier(n_neighbors=best_k)
bagging = BaggingClassifier(estimator=knn_base, n_estimators=100, random_state=42)
bagging.fit(X_train, Y_train)
results["Bagging (KNN k=9)"] = accuracy_score(Y_test, bagging.predict(X_test))

# 8c. Boosting (үндсэн загвар: SVM, probability=True)
svm_base = SVC(C=best_C, kernel='rbf', gamma='auto', probability=True)
boosting = AdaBoostClassifier(estimator=svm_base, n_estimators=50, random_state=42, algorithm='SAMME')
boosting.fit(X_train, Y_train)
results["Boosting (SVM)"] = accuracy_score(Y_test, boosting.predict(X_test))

print("\nНэгтгэх аргуудын үр дүн:")
print(f"{'Арга':<22}  {'Test Accuracy':>13}")
print("-" * 38)
for name, acc in results.items():
    print(f"{name:<22}  {acc:>13.4f}")

best_method = max(results, key=lambda k: results[k])
print(f"\nХамгийн сайн арга: {best_method}  (Test Accuracy = {results[best_method]:.4f})")
