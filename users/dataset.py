"""
Dataset Class - Matches UML Class Diagram
Handles data loading and cleaning operations for wind power forecasting.
"""
import os
import pandas as pd
import numpy as np
from django.conf import settings


class Dataset:
    """
    Dataset class for managing wind power data.
    
    Attributes:
        datasetPath (str): Path to the dataset file
        recordCount (int): Number of records in the dataset
    
    Methods:
        loadCSV(): Load data from CSV file
        cleanData(): Clean and preprocess the data
    """
    
    def __init__(self, datasetPath=None):
        """
        Initialize Dataset with optional path.
        
        Args:
            datasetPath (str, optional): Path to the dataset CSV file
        """
        self.datasetPath = datasetPath or os.path.join(
            settings.MEDIA_ROOT, 'wind_power_dataset_50000.csv'
        )
        self.recordCount = 0
        self._data = None
    
    def loadCSV(self):
        """
        Load data from CSV file.
        
        Returns:
            pd.DataFrame: Loaded dataset
        
        Raises:
            FileNotFoundError: If dataset file doesn't exist
        """
        if not os.path.exists(self.datasetPath):
            raise FileNotFoundError(f"Dataset not found at: {self.datasetPath}")
        
        self._data = pd.read_csv(self.datasetPath)
        self.recordCount = len(self._data)
        return self._data
    
    def cleanData(self):
        """
        Clean and preprocess the dataset.
        
        Operations performed:
        - Remove timestamp column if present
        - Handle missing values with median imputation
        - Handle anomalies (negative power values set to 0)
        
        Returns:
            pd.DataFrame: Cleaned dataset
        """
        if self._data is None:
            self.loadCSV()
        
        df = self._data.copy()
        
        # Drop timestamp if present
        if 'Timestamp' in df.columns:
            df = df.drop(columns=['Timestamp'])
        
        # Handle missing values with median imputation
        df = df.fillna(df.median())
        
        # Handle anomalies - negative power values
        if 'Active_Wind_Power_kW' in df.columns:
            df.loc[df['Active_Wind_Power_kW'] < 0, 'Active_Wind_Power_kW'] = 0
        
        self._data = df
        self.recordCount = len(df)
        return df
    
    def getData(self):
        """
        Get the current dataset.
        
        Returns:
            pd.DataFrame: Current dataset
        """
        if self._data is None:
            self.loadCSV()
        return self._data
    
    def getFeatures(self):
        """
        Get feature columns (excluding target variable).
        
        Returns:
            list: List of feature column names
        """
        if self._data is None:
            self.loadCSV()
        return [col for col in self._data.columns if col != 'Active_Wind_Power_kW']
    
    def getCorrelationMatrix(self):
        """
        Calculate correlation matrix for all features.
        
        Returns:
            pd.DataFrame: Correlation matrix
        """
        if self._data is None:
            self.loadCSV()
        return self._data.corr()
