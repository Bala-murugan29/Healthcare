import pandas as pd
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

def main():
    print("Loading data...")
    base_dir = "files"
    users_df = pd.read_csv(os.path.join(base_dir, "user_profiles.csv"))
    metrics_df = pd.read_csv(os.path.join(base_dir, "daily_health_metrics.csv"))
    risk_df = pd.read_csv(os.path.join(base_dir, "risk_assessment.csv"))

    print("Merging data...")
    # We only need the target variables from risk_df to merge with metrics_df
    risk_targets = risk_df[['user_id', 'date', 'risk_score', 'risk_category']]

    # Inner join so we only keep days with a risk assessment (every 5th day)
    df = pd.merge(metrics_df, risk_targets, on=['user_id', 'date'], how='inner')

    # Merge with user profiles
    df = pd.merge(df, users_df, on='user_id', how='inner')

    print(f"Dataset shape after merging: {df.shape}")

    print("Preprocessing & feature engineering...")
    # Drop identifier and target columns
    # signup_date and primary_goal are not physiological features, so we drop them.
    cols_to_drop = ['user_id', 'date', 'risk_score', 'risk_category', 'signup_date', 'primary_goal']
    X = df.drop(columns=cols_to_drop)
    y = df['risk_score']

    # One-hot encode categorical variables (gender, smoking_status, alcohol_use, baseline_activity_level, etc.)
    X = pd.get_dummies(X, drop_first=True)
    print(f"Feature set shape after one-hot encoding: {X.shape}")

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print("Scaling features...")
    from sklearn.preprocessing import StandardScaler
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    print("Training LSTM with PyTorch...")
    import torch
    import torch.nn as nn
    import torch.optim as optim
    from torch.utils.data import TensorDataset, DataLoader

    # Reshape X to (batch_size, sequence_length=1, features) for LSTM
    X_train_t = torch.tensor(X_train_scaled.astype('float32'), dtype=torch.float32).unsqueeze(1)
    y_train_t = torch.tensor(y_train.astype('float32').values, dtype=torch.float32).unsqueeze(1)
    X_test_t = torch.tensor(X_test_scaled.astype('float32'), dtype=torch.float32).unsqueeze(1)

    train_dataset = TensorDataset(X_train_t, y_train_t)
    train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)

    class LSTMRegressor(nn.Module):
        def __init__(self, input_size, hidden_size=64, num_layers=1):
            super().__init__()
            self.lstm = nn.LSTM(input_size, hidden_size, num_layers, batch_first=True)
            self.fc = nn.Linear(hidden_size, 1)

        def forward(self, x):
            out, _ = self.lstm(x)
            out = self.fc(out[:, -1, :])
            return out

    model = LSTMRegressor(input_size=X_train_t.shape[2])
    criterion = nn.MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.01)

    epochs = 100
    model.train()
    for epoch in range(epochs):
        epoch_loss = 0.0
        for inputs, targets in train_loader:
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, targets)
            loss.backward()
            optimizer.step()
            epoch_loss += loss.item()
        
        if (epoch + 1) % 5 == 0:
            print(f"Epoch {epoch+1}/{epochs}, Loss: {epoch_loss/len(train_loader):.4f}")

    print("Evaluating model...")
    model.eval()
    with torch.no_grad():
        y_pred_t = model(X_test_t)
        y_pred = y_pred_t.squeeze().numpy()
        
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print(f"Model Evaluation -> MAE: {mae:.2f}, R2 Score: {r2:.2f}")

    print("\nSaving model...")
    model_data = {
        'model_state_dict': model.state_dict(),
        'features': list(X.columns),
        'scaler': scaler
    }
    torch.save(model_data, 'health_risk_model_lstm.pt')
    print("Model saved to health_risk_model_lstm.pt successfully!")

if __name__ == "__main__":
    main()
