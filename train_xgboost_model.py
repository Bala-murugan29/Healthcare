import pandas as pd
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from xgboost import XGBRegressor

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

    # One-hot encode categorical variables
    X = pd.get_dummies(X, drop_first=True)
    
    # Ensure all feature names are valid for xgboost (it sometimes dislikes spaces or special characters in column names)
    import re
    regex = re.compile(r"\[|\]|<", re.IGNORECASE)
    X.columns = [regex.sub("_", col) if any(x in str(col) for x in set('[ ]<')) else col for col in X.columns.values]
    
    print(f"Feature set shape after one-hot encoding: {X.shape}")

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print("Training XGBRegressor...")
    model = XGBRegressor(n_estimators=100, random_state=42, learning_rate=0.1, max_depth=5)
    model.fit(X_train, y_train)

    print("Evaluating model...")
    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print(f"Model Evaluation -> MAE: {mae:.2f}, R2 Score: {r2:.2f}")

    print("\nTop 10 Feature Importances:")
    importances = model.feature_importances_
    feature_names = X.columns
    feature_importance_df = pd.DataFrame({'Feature': feature_names, 'Importance': importances})
    feature_importance_df = feature_importance_df.sort_values(by='Importance', ascending=False)
    print(feature_importance_df.head(10).to_string(index=False))

    print("\nSaving model...")
    model_data = {
        'model': model,
        'features': list(X.columns)
    }
    joblib.dump(model_data, 'health_risk_xgboost_model.joblib')
    print("Model saved to health_risk_xgboost_model.joblib successfully!")

if __name__ == "__main__":
    main()
