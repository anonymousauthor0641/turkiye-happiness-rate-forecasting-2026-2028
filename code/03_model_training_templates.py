
"""
Reusable model-training templates for the study.

This file defines compact ARIMA/ARIMAX, Prophet, LSTM and GRU constructors.
Exact hyperparameters and software versions MUST be reconciled with the final
manuscript before public release.
"""
import numpy as np

def fit_arimax(y_train, exog_train=None, order=(0,1,2)):
    from statsmodels.tsa.statespace.sarimax import SARIMAX
    return SARIMAX(
        y_train,
        exog=exog_train,
        order=order,
        enforce_stationarity=False,
        enforce_invertibility=False
    ).fit(disp=False)

def build_lstm(n_features, window=3, units=16, learning_rate=0.001):
    from tensorflow.keras import Sequential
    from tensorflow.keras.layers import LSTM, Dense, Input
    from tensorflow.keras.optimizers import Adam
    model = Sequential([
        Input(shape=(window, n_features)),
        LSTM(units, activation="tanh"),
        Dense(1)
    ])
    model.compile(optimizer=Adam(learning_rate=learning_rate), loss="mse")
    return model

def build_gru(n_features, window=3, units=16, learning_rate=0.001):
    from tensorflow.keras import Sequential
    from tensorflow.keras.layers import GRU, Dense, Input
    from tensorflow.keras.optimizers import Adam
    model = Sequential([
        Input(shape=(window, n_features)),
        GRU(units, activation="tanh"),
        Dense(1)
    ])
    model.compile(optimizer=Adam(learning_rate=learning_rate), loss="mse")
    return model

def build_prophet(regressors=None):
    from prophet import Prophet
    model = Prophet()
    for r in (regressors or []):
        model.add_regressor(r)
    return model
