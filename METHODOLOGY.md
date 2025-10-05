# Methodology

This document explains the technical approach and methodology used in the NBA Game Prediction project.

## Table of Contents

1. [Data Collection](#data-collection)
2. [Feature Engineering](#feature-engineering)
3. [Model Selection](#model-selection)
4. [Validation Strategy](#validation-strategy)
5. [Evaluation Metrics](#evaluation-metrics)
6. [Betting Simulation](#betting-simulation)

---

## Data Collection

### Source
- **Dataset**: NBA Games from Dataquest
- **Source**: Basketball Reference (scraped data)
- **Period**: Multiple seasons (varies by dataset)
- **Records**: ~17,772 games
- **Features**: 150+ original features

### Data Quality
- No missing values in critical columns
- Pre-cleaned and validated by Dataquest
- Consistent date formatting
- Complete game statistics

---

## Feature Engineering

### 1. Rolling Statistics (Lagged Features)

**Purpose**: Capture recent team performance without data leakage.

**Implementation**:
```python
# For each team, calculate rolling mean of last N games
rolling_avg = team_stats.shift(1).rolling(window=N, min_periods=1).mean()
```

**Key Points**:
- Always use `.shift(1)` to prevent data leakage
- `min_periods=1` handles early season games
- Applied to: points, field goal %, assists, rebounds, etc.
- Windows: 5 games and 10 games

### 2. Momentum Features

**Win Streak**: 
- Positive values = current win streak
- Negative values = current loss streak
- Calculated game-by-game per team

**Recent Form**:
- Number of wins in last 5 games
- Range: 0-5
- Captures short-term performance trends

### 3. Rest Days

**Calculation**: Days between consecutive games for each team

**Impact**: 
- Back-to-back games (0-1 days rest) may affect performance
- Extended rest (3+ days) may impact rhythm

**Implementation**:
```python
rest_days = current_game_date - previous_game_date (in days)
```

### 4. Head-to-Head Record

**Purpose**: Capture matchup-specific dynamics

**Features**:
- H2H wins this season
- H2H games played this season
- H2H win percentage

**Important**: Only uses games BEFORE the current game (no leakage)

### 5. Cumulative Season Statistics

**Purpose**: Track season-long performance trends

**Features**:
- Cumulative wins
- Cumulative games played
- Cumulative win percentage

**Note**: Resets each season, always uses data up to (but not including) current game

### 6. Contextual Features

- **Month**: Captures seasonal effects
- **Day of Week**: Weekend vs weekday patterns
- **Is Home**: Home court advantage indicator

---

## Model Selection

### Models Implemented

#### 1. Logistic Regression
- **Type**: Linear model
- **Pros**: Interpretable, fast, good baseline
- **Cons**: Assumes linear relationships
- **Use Case**: Baseline comparison

#### 2. Random Forest
- **Type**: Ensemble of decision trees
- **Pros**: Handles non-linear relationships, robust
- **Cons**: Can overfit, less interpretable
- **Hyperparameters**: 
  - n_estimators=200
  - max_depth=10
  - min_samples_split=20

#### 3. XGBoost
- **Type**: Gradient boosting
- **Pros**: High performance, handles interactions well
- **Cons**: Requires tuning, can overfit
- **Hyperparameters**:
  - n_estimators=200
  - max_depth=6
  - learning_rate=0.05
  - subsample=0.8

#### 4. LightGBM
- **Type**: Gradient boosting (faster than XGBoost)
- **Pros**: Very fast training, high performance
- **Cons**: Can overfit on small datasets
- **Hyperparameters**: Similar to XGBoost

### Model Selection Criteria

Models chosen based on:
1. **Performance**: Ability to predict game outcomes
2. **Interpretability**: Understanding feature importance
3. **Robustness**: Generalization to new seasons
4. **Speed**: Training and prediction time

---

## Validation Strategy

### Time-Series Cross-Validation

**Problem**: Random train/test split causes data leakage in time-series data.

**Solution**: Season-by-season validation

```
Training Data: Seasons 1, 2, 3, ..., N-2
Test Data: Seasons N-1, N
```

**Why This Matters**:
- Simulates real-world prediction (using past to predict future)
- Prevents model from "seeing the future"
- Tests generalization to new seasons

### Alternative Approaches Considered

1. **Random Split**: ❌ Causes data leakage
2. **K-Fold CV**: ❌ Mixes past and future
3. **Rolling Window**: ✅ Good alternative (more complex)
4. **Season-by-Season**: ✅ Implemented (best balance)

---

## Evaluation Metrics

### 1. Accuracy
```
Accuracy = (TP + TN) / (TP + TN + FP + FN)
```
- **Interpretation**: Overall correctness
- **Baseline**: ~59% (always predict home team wins)
- **Target**: Beat baseline by 5-10%

### 2. ROC AUC
```
Area Under the Receiver Operating Characteristic Curve
```
- **Range**: 0.5 (random) to 1.0 (perfect)
- **Interpretation**: Ability to distinguish wins from losses
- **Target**: 0.70+

### 3. Log Loss
```
Log Loss = -mean(y_true * log(y_pred) + (1-y_true) * log(1-y_pred))
```
- **Interpretation**: Penalizes confident wrong predictions
- **Lower is better**
- **Target**: < 0.65

### 4. Confusion Matrix

|              | Predicted Loss | Predicted Win |
|--------------|---------------|---------------|
| **Actual Loss** | True Negative  | False Positive |
| **Actual Win**  | False Negative | True Positive  |

### 5. Feature Importance

- **Tree Models**: Based on split gain/frequency
- **Logistic Regression**: Based on coefficient magnitude
- **Interpretation**: Which features drive predictions

---

## Betting Simulation

### Simulation Setup

**Assumptions**:
- Standard American odds: -110 (bet $1.10 to win $1.00)
- Equal stake on each bet ($1.10)
- Only bet when model confidence > threshold

### Metrics

1. **Number of Bets**: How many games meet threshold
2. **Win Rate**: Percentage of correct predictions
3. **Total Profit/Loss**: Net profit after all bets
4. **ROI**: Return on Investment percentage

```
ROI = (Total Profit / Total Wagered) × 100%
```

### Break-Even Analysis

With -110 odds, you need **52.4% win rate** to break even:
```
Win $1.00 × 0.524 - Lose $1.10 × 0.476 = $0.00
```

### Confidence Thresholds

Test multiple thresholds (0.50, 0.52, 0.55, 0.58, 0.60):
- **Lower threshold**: More bets, lower win rate
- **Higher threshold**: Fewer bets, higher win rate
- **Optimal**: Maximum ROI (varies by model)

### Limitations

⚠️ **Important Notes**:
1. Real odds vary by bookmaker and line movement
2. Does not account for:
   - Betting limits
   - Line shopping opportunities
   - Injury news
   - Public betting percentages
3. Past performance ≠ future results
4. **For educational purposes only**

---

## Technical Implementation Details

### Avoiding Data Leakage

**Critical**: All features must use only past information

✅ **Correct**:
```python
rolling_avg = df.groupby('team')['pts'].transform(
    lambda x: x.shift(1).rolling(5).mean()
)
```

❌ **Wrong** (causes leakage):
```python
rolling_avg = df.groupby('team')['pts'].transform(
    lambda x: x.rolling(5).mean()  # includes current game!
)
```

### Handling Season Boundaries

- Rolling averages reset at season start (min_periods=1)
- Cumulative stats reset each season
- H2H records reset each season

### Computational Considerations

- Rolling calculations: O(n) per feature
- H2H calculations: O(n²) worst case (optimized to O(n log n))
- Model training: Depends on model type
- Total runtime: ~2-5 minutes on modern hardware

---

## Future Methodology Improvements

1. **Advanced Features**:
   - Player-level statistics (starters, bench)
   - Injury impacts
   - Travel distance
   - Schedule density

2. **Advanced Models**:
   - Ensemble stacking
   - Neural networks
   - LSTM for sequential patterns

3. **Better Validation**:
   - Walk-forward optimization
   - Cross-validation within seasons
   - Out-of-sample betting simulation

4. **Hyperparameter Tuning**:
   - Bayesian optimization
   - Grid search with cross-validation
   - Feature selection optimization

---

## References

1. Scikit-learn Documentation: https://scikit-learn.org/
2. XGBoost Documentation: https://xgboost.readthedocs.io/
3. "Applied Predictive Modeling" - Kuhn & Johnson
4. "Feature Engineering for Machine Learning" - Zheng & Casari