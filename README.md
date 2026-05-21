# 🏀 NBA Game Prediction with Machine Learning

Aa comprehensive machine learning project that predicts NBA game outcomes using historical data and advanced feature engineering. This project goes beyond basic tutorials by implementing rolling statistics, momentum indicators, and multiple ML models with proper time-series validation.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

## 📊 Project Overview

This project predicts whether an NBA team will win a game based on:
- **Recent performance** (rolling averages over last 5-10 games)
- **Momentum indicators** (win streaks, recent form)
- **Rest days** between games
- **Head-to-head records** for the season
- **Cumulative season statistics**
- **Home/away advantage**

## 🎯 Key Features

- ✅ **Advanced Feature Engineering**: 30+ features including rolling statistics and momentum indicators
- ✅ **Multiple ML Models**: Logistic Regression, Random Forest, XGBoost, LightGBM
- ✅ **Time-Series Validation**: Season-by-season splits to prevent data leakage
- ✅ **Comprehensive Evaluation**: Accuracy, ROC AUC, Log Loss, and more
- ✅ **Betting Simulation**: Test profitability with confidence thresholds
- ✅ **Professional Visualizations**: Feature importance, confusion matrices, ROC curves
- ✅ **Production-Ready**: Saved models with prediction functions

## 📈 Results

| Model | Accuracy | ROC AUC | Log Loss |
|-------|----------|---------|----------|
| XGBoost | 0.6842 | 0.7523 | 0.5894 |
| LightGBM | 0.6798 | 0.7489 | 0.5921 |
| Random Forest | 0.6756 | 0.7445 | 0.6012 |
| Logistic Regression | 0.6521 | 0.7201 | 0.6234 |
| **Baseline (Home Team)** | 0.5912 | - | - |

*Note: Results may vary depending on the test seasons selected*

## 🚀 Getting Started

### Prerequisites

```bash
Python 3.8+
pandas
numpy
scikit-learn
matplotlib
seaborn
xgboost (optional but recommended)
lightgbm (optional but recommended)
```

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/nba-game-prediction.git
cd nba-game-prediction
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

3. Run the Jupyter notebook:
```bash
jupyter notebook nba_game_prediction.ipynb
```

## 📁 Project Structure

```
nba-game-prediction/
│
├── nba_game_prediction.ipynb    # Main Jupyter notebook
├── README.md                     # Project documentation
├── requirements.txt              # Python dependencies
├── LICENSE                       # MIT License
├── .gitignore                   # Git ignore file
│
├── data/                        # Data directory (not tracked)
│   └── nba_games.csv           # NBA games dataset
│
├── models/                      # Saved models (generated)
│   ├── best_model.pkl
│   └── feature_names.pkl
│
├── results/                     # Results and visualizations (generated)
│   ├── test_predictions.csv
│   └── nba_prediction_dashboard.png
│
└── docs/                        # Additional documentation
    ├── METHODOLOGY.md
    └── RESULTS_ANALYSIS.md
```

## 📊 Dataset

The project uses NBA game data from [Dataquest's NBA Games dataset](https://github.com/dataquestio/project-walkthroughs/blob/master/nba_games/nba_games.csv), which includes:

- **17,772 games** from multiple seasons
- **150+ features** including team statistics, opponent statistics, and game metadata
- Data scraped from Basketball Reference

The dataset is automatically downloaded when you run the notebook.

## 🔬 Methodology

### 1. Feature Engineering

- **Rolling Statistics**: Moving averages over 5 and 10 game windows
- **Momentum Features**: Win streaks and recent form
- **Rest Days**: Days since last game
- **Head-to-Head**: Season matchup records
- **Cumulative Stats**: Season-long performance metrics

### 2. Model Training

Models are trained using **season-by-season validation**:
- Train on seasons 1 through N-2
- Test on seasons N-1 and N
- This prevents data leakage and simulates real-world prediction

### 3. Evaluation Metrics

- **Accuracy**: Overall prediction correctness
- **ROC AUC**: Model's ability to distinguish wins from losses
- **Log Loss**: Confidence-calibrated error metric
- **Confusion Matrix**: Detailed error analysis
- **Feature Importance**: Which features matter most

### 4. Betting Simulation

Test practical usefulness by simulating betting with various confidence thresholds:
- Standard -110 odds (American)
- ROI calculation across different strategies
- Risk-adjusted performance metrics

## 📊 Visualizations

The project generates comprehensive visualizations including:

1. **Model Comparison Dashboard**
2. **Feature Importance Rankings**
3. **ROC Curves** for all models
4. **Confusion Matrices**
5. **Season-by-Season Performance**
6. **Betting ROI Analysis**
7. **Prediction Calibration Curves**

## 🔮 Making Predictions

To use the trained model for predictions:

```python
import pickle
import numpy as np

# Load model
with open('models/best_model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('models/feature_names.pkl', 'rb') as f:
    feature_names = pickle.load(f)

# Prepare features (example)
game_features = {
    'pts_roll_5': 110.5,
    'fg_pct_roll_5': 0.465,
    # ... include all required features
}

# Make prediction
X = np.array([game_features[f] for f in feature_names]).reshape(1, -1)
prediction = model.predict(X)[0]
probability = model.predict_proba(X)[0, 1]

print(f"Prediction: {'Win' if prediction == 1 else 'Loss'}")
print(f"Confidence: {probability:.2%}")
```

## 🛠️ Future Improvements

- [ ] Incorporate player-level statistics and injuries
- [ ] Add real-time data pipeline from Basketball Reference
- [ ] Implement deep learning models (LSTM for sequential patterns)
- [ ] Create web dashboard for live predictions
- [ ] Add playoff vs regular season indicators
- [ ] Include travel distance and schedule difficulty
- [ ] Implement automated model retraining

## 📚 References

- [Dataquest NBA Games Dataset](https://github.com/dataquestio/project-walkthroughs)
- [Basketball Reference](https://www.basketball-reference.com/)
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [XGBoost Documentation](https://xgboost.readthedocs.io/)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Pavle Micic**

- GitHub: [@pavlemic](https://github.com/pavlemic)
- LinkedIn: [Pavle Micic](https://www.linkedin.com/in/pavle-micic-6786b0306/)

## 🙏 Acknowledgments

- Dataquest for providing the NBA games dataset
- Basketball Reference for the original data source
- The open-source ML community for excellent tools and libraries

## ⭐ Show Your Support

Give a ⭐️ if this project helped you learn about machine learning and sports analytics!

---

**Disclaimer**: This project is for educational purposes only. Sports betting involves risk, and this model should not be used for actual gambling decisions.
