"""
Data analysis and predictions module
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import warnings

warnings.filterwarnings('ignore')


class DataAnalyzer:
    
    def __init__(self):
        self.models = {}
        self.scalers = {}

    def load_csv(self, file_path: str) -> pd.DataFrame:
        """Load CSV file"""
        try:
            return pd.read_csv(file_path)
        except Exception as e:
            return pd.DataFrame({'error': [str(e)]})

    def get_statistics(self, df: pd.DataFrame) -> dict:
        """Get comprehensive statistics"""
        stats = {}
        
        for column in df.select_dtypes(include=[np.number]).columns:
            stats[column] = {
                'mean': float(df[column].mean()),
                'median': float(df[column].median()),
                'std': float(df[column].std()),
                'min': float(df[column].min()),
                'max': float(df[column].max()),
                'quartile_25': float(df[column].quantile(0.25)),
                'quartile_75': float(df[column].quantile(0.75))
            }
        
        return stats

    def get_correlations(self, df: pd.DataFrame) -> dict:
        """Get correlation matrix"""
        numeric_df = df.select_dtypes(include=[np.number])
        corr_matrix = numeric_df.corr()
        return corr_matrix.to_dict()

    def predict_linear(self, X, y, test_size=0.2):
        """Linear regression prediction"""
        try:
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size)
            
            model = LinearRegression()
            model.fit(X_train, y_train)
            
            score = model.score(X_test, y_test)
            predictions = model.predict(X_test)
            
            return {
                'accuracy': float(score),
                'predictions': predictions.tolist(),
                'coefficients': model.coef_.tolist()
            }
        except Exception as e:
            return {'error': str(e)}

    def predict_classification(self, X, y, test_size=0.2):
        """Random Forest classification"""
        try:
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size)
            
            model = RandomForestClassifier(n_estimators=100)
            model.fit(X_train, y_train)
            
            score = model.score(X_test, y_test)
            predictions = model.predict(X_test)
            
            return {
                'accuracy': float(score),
                'predictions': predictions.tolist(),
                'feature_importance': model.feature_importances_.tolist()
            }
        except Exception as e:
            return {'error': str(e)}

    def detect_outliers(self, df: pd.DataFrame, std_threshold: float = 3) -> dict:
        """Detect outliers using standard deviation"""
        outliers = {}
        numeric_df = df.select_dtypes(include=[np.number])
        
        for column in numeric_df.columns:
            z_scores = np.abs((numeric_df[column] - numeric_df[column].mean()) / numeric_df[column].std())
            outlier_indices = np.where(z_scores > std_threshold)[0].tolist()
            outliers[column] = outlier_indices
        
        return outliers

    def interpolate_missing(self, df: pd.DataFrame) -> pd.DataFrame:
        """Handle missing values"""
        return df.fillna(df.mean(numeric_only=True))
