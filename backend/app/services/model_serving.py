import pandas as pd

class ModelService:
    def __init__(self):
        from ..config import settings
        self.model_path = settings.MODEL_PATH
        self.model = None
        self.load_model()

    def load_model(self):
        import joblib, os
        if os.path.exists(self.model_path):
            print(f"[INFO] Loading model from {self.model_path}")
            self.model = joblib.load(self.model_path)
        else:
            print(f"[WARN] Model not found at {self.model_path}")
            self.model = None

    def predict(self, X):
        if self.model is None:
            raise RuntimeError("Model not loaded.")

        # ✅ Always ensure X is a DataFrame
        if not isinstance(X, pd.DataFrame):
            X = pd.DataFrame(X)

        expected_features = [
            'monthly_income_vnd', 'existing_debt_vnd', 'loan_amount_vnd',
            'credit_score', 'cic_score', 'years_employed',
            'dti', 'debt_to_income', 'expense_ratio'
        ]

        # ✅ Fill in missing columns
        for col in expected_features:
            if col not in X.columns:
                X[col] = 0

        X = X[expected_features].fillna(0)
        probs = self.model.predict_proba(X)[:, 1]
        return probs.tolist()
