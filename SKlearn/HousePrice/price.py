# Importing required libraries
import numpy as np
import pandas as pd

# Loading dataset
dataset = pd.read_csv("kc_house_data.csv")
print(dataset.head())

# Extracting year and month from date
dataset["date"] = pd.to_datetime(dataset["date"])
dataset["sale_year"] = dataset["date"].dt.year
dataset["sale_month"] = dataset["date"].dt.month

# Selecting features (X) and target (y)
X = dataset.drop(['id', 'date', 'price'], axis=1)
y = dataset['price'].values

# Display shape of data
print('-'*80)
print(f'Shape of X is {X.shape}\nShape of y is {y.shape}')

# Splitting dataset into training and testing sets
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0
)

print('-'*80)
print(f"Length of X_train: {len(X_train)}\nLength of X_test: {len(X_test)}")
print(f"Length of y_train: {len(y_train)}\nLength of y_test: {len(y_test)}")

# Handling missing values, encoding categoricals, and Feature Scaling
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

categorical_cols = ['zipcode']
numeric_cols = [col for col in X.columns if col not in categorical_cols]

numeric_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler())
])

categorical_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('onehot', OneHotEncoder(handle_unknown='ignore', sparse_output=False))
])

preprocessor = ColumnTransformer(transformers=[
    ('num', numeric_transformer, numeric_cols),
    ('cat', categorical_transformer, categorical_cols)
])

X_train = preprocessor.fit_transform(X_train)
X_test = preprocessor.transform(X_test)

# Evaluation metrics
from sklearn.metrics import r2_score, mean_absolute_error, root_mean_squared_error


# ============================================================
# 1. Linear Regression
# ============================================================
from sklearn.linear_model import LinearRegression
regressor = LinearRegression()
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)

print('\n'+'-'*20+'Scores on the Test set'+'-'*20)
print("R2 Score: {:.2%}".format(r2_score(y_test, y_pred)))

# ============================================================
# 2. KNN Regressor
# ============================================================
from sklearn.neighbors import KNeighborsRegressor
regressor = KNeighborsRegressor()
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)

print('\n'+'-'*20+'Scores on the Test set'+'-'*20)
print("R2 Score: {:.2%}".format(r2_score(y_test, y_pred)))

# ============================================================
# 3. Support Vector Regression
# ============================================================
from sklearn.svm import SVR
from sklearn.compose import TransformedTargetRegressor
regressor = TransformedTargetRegressor(regressor=SVR(), transformer=StandardScaler())
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)

print('\n'+'-'*20+'Scores on the Test set'+'-'*20)
print("R2 Score: {:.2%}".format(r2_score(y_test, y_pred)))


# ============================================================
# 4. Decision Tree Regressor
# ============================================================
from sklearn.tree import DecisionTreeRegressor
regressor = DecisionTreeRegressor(random_state=0)
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)

print('\n'+'-'*20+'Scores on the Test set'+'-'*20)
print("R2 Score: {:.2%}".format(r2_score(y_test, y_pred)))
print("MAE:      ${:,.0f}".format(mean_absolute_error(y_test, y_pred)))
print("RMSE:     ${:,.0f}".format(root_mean_squared_error(y_test, y_pred)))


# ============================================================
# 5. Random Forest Regressor
# ============================================================
from sklearn.ensemble import RandomForestRegressor
regressor = RandomForestRegressor(random_state=0, n_jobs=-1)
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)

print('\n'+'-'*20+'Scores on the Test set'+'-'*20)
print("R2 Score: {:.2%}".format(r2_score(y_test, y_pred)))


# ============================================================
# 6. Gradient Boosting Regressor
# ============================================================
from sklearn.ensemble import GradientBoostingRegressor
regressor = GradientBoostingRegressor(random_state=0)
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)

print('\n'+'-'*20+'Scores on the Test set'+'-'*20)
print("R2 Score: {:.2%}".format(r2_score(y_test, y_pred)))


# ============================================================
# 7. AdaBoost Regressor
# ============================================================
from sklearn.ensemble import AdaBoostRegressor
regressor = AdaBoostRegressor(random_state=0)
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)

print('\n'+'-'*20+'Scores on the Test set'+'-'*20)
print("R2 Score: {:.2%}".format(r2_score(y_test, y_pred)))


# ============================================================
# Model 8: XGBoost Regressor
# ============================================================
# Extreme Gradient Boosting: optimized, regularized gradient boosting built for speed and accuracy
# Note: Requires 'pip install xgboost' if not already installed
from xgboost import XGBRegressor
regressor = XGBRegressor(random_state=0, n_jobs=-1)
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)

print('\n'+'-'*20+'Scores on the Test set'+'-'*20)
print("R2 Score: {:.2%}".format(r2_score(y_test, y_pred)))


# ============================================================
# Model 9: Ridge Regression (L2 Regularized Linear Model)
# ============================================================
# Adds an L2 penalty (alpha) to shrink large coefficients and prevent overfitting on many dummy columns
from sklearn.linear_model import Ridge
regressor = Ridge(alpha=1.0, random_state=0)
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)

print('\n'+'-'*20+'Scores on the Test set'+'-'*20)
print("R2 Score: {:.2%}".format(r2_score(y_test, y_pred)))
