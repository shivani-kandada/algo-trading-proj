import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

def train_and_predict(df, stock_symbol):
    """
    Trains a Decision Tree model to predict next-day price movement.
    """
    print(f"\n--- Running ML Prediction for {stock_symbol} ---")
    
    # 1. Feature Engineering: Create the target variable 'price_up'
    # The target is 1 if the next day's close is higher than today's, else 0
    df['price_up'] = (df['close'].shift(-1) > df['close']).astype(int)

    # 2. Select Features (X) and Target (y)
    # We use indicators that are known today to predict tomorrow
    features = ['RSI_14', 'SMA_20', 'SMA_50', 'volume']
    df_model = df[features + ['price_up']].dropna() # Drop rows with NaN values

    if len(df_model) < 20:
        print("Not enough data for ML prediction.")
        return

    X = df_model[features]
    y = df_model['price_up']

    # 3. Split data into training and testing sets (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 4. Train the Model
    model = DecisionTreeClassifier(max_depth=5, random_state=42)
    model.fit(X_train, y_train)

    # 5. Evaluate the Model
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    print(f"ML Model Accuracy for {stock_symbol}: {accuracy:.2%}")