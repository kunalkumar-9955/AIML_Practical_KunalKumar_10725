"""
Practical 26: Min-Max Scaling and Standardization.
Install: pip install numpy scikit-learn
Run: python Practical_26_Scaling_Standardization.py
"""

import numpy as np
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Two numerical features with different ranges.
data = np.array([
    [20, 1500],
    [25, 2200],
    [30, 1800],
    [35, 3000],
    [40, 2500],
], dtype=float)

if __name__ == "__main__":
    minmax = MinMaxScaler()
    standard = StandardScaler()

    print("Original data:\\n", data)
    print("\\nMin-Max scaled data (range 0 to 1):\\n", minmax.fit_transform(data))
    print("\\nStandardized data (mean 0, standard deviation 1):\\n",
          standard.fit_transform(data))
