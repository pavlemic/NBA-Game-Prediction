# Quick Start Guide

Get up and running with NBA Game Prediction in 5 minutes! ⚡

## 🚀 Fastest Way (Google Colab - No Installation)

1. Open [Google Colab](https://colab.research.google.com/)
2. Click **File → Upload notebook**
3. Upload `nba_game_prediction.ipynb`
4. Click **Runtime → Run all**
5. Done! ✨

## 💻 Local Setup (5 Steps)

```bash
# 1. Clone repository
git clone https://github.com/pavlemic/NBA-Game-Prediction.git
cd nba-game-prediction

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start Jupyter
jupyter notebook

# 5. Open nba_game_prediction.ipynb and run all cells
```

## 📊 What You'll Get

After running the notebook:

✅ **Trained ML models** (Random Forest, XGBoost, LightGBM)  
✅ **Performance metrics** (Accuracy: ~68%, ROC AUC: ~0.75)  
✅ **Feature importance** rankings  
✅ **Betting simulation** results  
✅ **Professional visualizations**  
✅ **Saved models** for future predictions  

## 🎯 Quick Commands

```bash
# Run verification
python -c "import pandas, numpy, sklearn; print('✓ Ready!')"

# Install optional packages
pip install xgboost lightgbm

# Run single prediction (after training)
python predict.py --features feature_values.json
```

## 📁 Key Files

| File | Description |
|------|-------------|
| `nba_game_prediction.ipynb` | Main notebook - start here |
| `requirements.txt` | Python dependencies |
| `README.md` | Full documentation |
| `SETUP.md` | Detailed setup instructions |
| `METHODOLOGY.md` | Technical approach |

## ⚙️ Customize

```python
# In the notebook, modify these cells:

# Change test seasons
train_mask, test_mask, _, _ = create_season_splits(df_model, test_seasons=3)

# Adjust model parameters
rf = RandomForestClassifier(n_estimators=500, max_depth=15)

# Use different features
feature_cols = ['pts_roll_5', 'win_streak', 'is_home']
```

## 🐛 Problems?

**Notebook won't run?**
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

**Dataset not found?**
- The notebook auto-downloads it
- Or manually: `curl -O <dataset-url>`

**Out of memory?**
- Reduce `n_estimators` in models
- Use Google Colab (free 12GB RAM)

## 📚 Learn More

- **Full setup**: See [SETUP.md](SETUP.md)
- **How it works**: See [METHODOLOGY.md](METHODOLOGY.md)
- **Contribute**: See [CONTRIBUTING.md](CONTRIBUTING.md)

## 🎓 Tutorial Walkthrough

### 1. Data Exploration (Cells 1-5)
- Load and inspect NBA game data
- Check for missing values
- Understand data structure

### 2. Feature Engineering (Cells 6-10)
- Create rolling averages (last 5/10 games)
- Calculate win streaks and momentum
- Add rest days and head-to-head records

### 3. Model Training (Cells 11-15)
- Train multiple models
- Use time-series validation (no data leakage!)
- Compare performance

### 4. Evaluation (Cells 16-20)
- Analyze accuracy, ROC AUC, log loss
- Visualize confusion matrices
- Study feature importance

### 5. Betting Simulation (Cells 21-24)
- Test profitability
- Calculate ROI
- Find optimal confidence thresholds

## 💡 Pro Tips

1. **Start with defaults** - the notebook works out of the box
2. **Run cells in order** - they build on each other
3. **Read the markdown** - explanations before each code section
4. **Experiment freely** - change parameters and see what happens
5. **Save your work** - export models and visualizations

## 🏆 Expected Results

After running the complete notebook:

```
Best Model: XGBoost
├─ Accuracy: 0.6842 (+15.7% vs baseline)
├─ ROC AUC: 0.7523
└─ Log Loss: 0.5894

Top Features:
├─ pts_roll_5 (points in last 5 games)
├─ cumulative_win_pct (season win %)
└─ fg_pct_roll_5 (shooting % last 5 games)

Betting Simulation (threshold 0.55):
├─ Win Rate: 59.3%
├─ ROI: +4.2%
└─ 847 bets placed
```

## 🎉 You're Ready!

Now you can:
- ✅ Predict NBA game outcomes
- ✅ Understand model performance
- ✅ Identify important features
- ✅ Simulate betting strategies
- ✅ Deploy models for production

**Next**: Read [METHODOLOGY.md](METHODOLOGY.md) to understand the technical details!

---

**Questions?** Open an issue on GitHub or check the full documentation.