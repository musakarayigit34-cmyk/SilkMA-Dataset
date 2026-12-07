import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import (r2_score,mean_absolute_error,mean_squared_error,mean_absolute_percentage_error)

# Loading Dataset
df = pd.read_excel("silkma_dataset.xlsx") # Dataset Path

# Dependent (input) Variables
X = df[[
    "degumming_amount",
    "degumming_time",
    "degumming_chemical",
    "silk_fibroin_ratio",
    "solution_temperature",
    "solution_time",
    "methacrylation_chemical",
    "methacrylation_amount",
    "reaction_temperature",
    "stirring_speed",
    "reaction_time",
    "dialysis_time",
    "MWCO_Lower",
    "MWCO_Upper"
]]

# Independent (output) Variable
y = df["degree_of_methacrylation"]
# Trainig-Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=10)

# GRADIENT BOOSTING REGRESSION HYPERPARAMETERS
N_ESTIMATORS = 50         # Number of boosting stages
LEARNING_RATE = 0.1       # Learning Rate
LOSS = "squared_error"    # loss function
MAX_DEPTH = 3             # Decision tree maximum depth
MIN_SAMPLES_SPLIT = 4     # Minimum number of samples for splitting
MIN_SAMPLES_LEAF = 2      # Minimum number of samples for a leaf
SUBSAMPLE = 1.0           # Data proportion to be used for each tree
MAX_FEATURES = None       # Number of features to be used at each split
RANDOM_STATE = 10         # number of dataset splits


# GRADIENT BOOSTING REGRESSION MODEL
regression = GradientBoostingRegressor(
    n_estimators=N_ESTIMATORS,
    learning_rate=LEARNING_RATE,
    loss=LOSS,
    max_depth=MAX_DEPTH,
    min_samples_split=MIN_SAMPLES_SPLIT,
    min_samples_leaf=MIN_SAMPLES_LEAF,
    subsample=SUBSAMPLE,
    max_features=MAX_FEATURES,
    random_state=RANDOM_STATE
)

# Training Model
regression.fit(X_train, y_train)

# PERFORMANS METRICS
def metrics(y_real, y_pred, p):
    n = len(y_real)
    r2 = r2_score(y_real, y_pred)
    mae = mean_absolute_error(y_real, y_pred)
    mse = mean_squared_error(y_real, y_pred)
    rmse = np.sqrt(mse)
    mape = mean_absolute_percentage_error(y_real, y_pred) * 100
    return [r2, mae, mse, rmse, mape]

# Predictions
p = X_train.shape[1]
y_pred_train = regression.predict(X_train)
y_pred_test = regression.predict(X_test)

# Metrics Table
result = pd.DataFrame(
    {
        "Eğitim": metrics(y_train, y_pred_train, p),
        "Test": metrics(y_test, y_pred_test, p)
    },
    index=["R²","MAE","MSE","RMSE","MAPE (%)"]
)
print("----------    Model Metrikleri    ----------")
print(result.round(4))
