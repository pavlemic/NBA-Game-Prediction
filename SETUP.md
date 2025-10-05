# Setup Guide

This guide will help you set up the NBA Game Prediction project on your local machine.

## Prerequisites

### Required Software

- **Python 3.8 or higher**
  - Check version: `python --version`
  - Download: [python.org](https://www.python.org/downloads/)

- **pip** (Python package manager)
  - Usually comes with Python
  - Check: `pip --version`

- **Git** (for cloning repository)
  - Check: `git --version`
  - Download: [git-scm.com](https://git-scm.com/)

### Optional but Recommended

- **Jupyter Notebook** or **JupyterLab**
- **Virtual environment manager** (venv, conda)
- **VS Code** or another IDE with Jupyter support

## Installation Steps

### 1. Clone the Repository

```bash
# Using HTTPS
git clone https://github.com/pavlemic/NBA-Game-Prediction.git

# OR using SSH
git clone git@github.com:pavlemic/NBA-Game-Prediction.git

# Navigate to project directory
cd nba-game-prediction
```

### 2. Create Virtual Environment (Recommended)

#### Using venv (Python built-in)

```bash
# Create virtual environment
python -m venv venv

# Activate on macOS/Linux
source venv/bin/activate

# Activate on Windows
venv\Scripts\activate

# You should see (venv) in your terminal prompt
```

#### Using Conda

```bash
# Create conda environment
conda create -n nba-prediction python=3.10

# Activate environment
conda activate nba-prediction
```

### 3. Install Dependencies

```bash
# Install all required packages
pip install -r requirements.txt

# Verify installation
pip list
```

#### Install Optional Packages

```bash
# For better performance (optional)
pip install xgboost lightgbm

# For development (optional)
pip install pytest black flake8
```

### 4. Download the Dataset

The notebook will automatically download the dataset, but you can also do it manually:

```bash
# Create data directory
mkdir -p data

# Download dataset
curl -o data/nba_games.csv https://raw.githubusercontent.com/dataquestio/project-walkthroughs/master/nba_games/nba_games.csv
```

### 5. Launch Jupyter Notebook

```bash
# Start Jupyter Notebook
jupyter notebook

# OR start JupyterLab (more modern interface)
jupyter lab

# Your browser should open automatically
# Navigate to nba_game_prediction.ipynb
```

### 6. Run the Notebook

1. Open `nba_game_prediction.ipynb` in Jupyter
2. Click **Cell → Run All** or run cells one by one
3. Wait for completion (takes 2-5 minutes)

## Troubleshooting

### Common Issues

#### 1. Python Version Error

**Error**: `Python 3.8+ required`

**Solution**:
```bash
# Check your Python version
python --version

# If too old, install newer version from python.org
# Or use pyenv to manage multiple Python versions
```

#### 2. Package Installation Fails

**Error**: `pip install fails` or `ModuleNotFoundError`

**Solution**:
```bash
# Upgrade pip
pip install --upgrade pip

# Install packages one by one
pip install pandas numpy scikit-learn matplotlib seaborn

# If XGBoost fails, skip it (notebook will work without it)
pip install xgboost  # optional
```

#### 3. Jupyter Not Found

**Error**: `command not found: jupyter`

**Solution**:
```bash
# Install Jupyter
pip install jupyter notebook

# Or install JupyterLab
pip install jupyterlab
```

#### 4. Dataset Download Fails

**Error**: `FileNotFoundError: nba_games.csv`

**Solution**:
```bash
# Manual download
mkdir -p data
cd data
wget https://raw.githubusercontent.com/dataquestio/project-walkthroughs/master/nba_games/nba_games.csv

# OR use curl
curl -O https://raw.githubusercontent.com/dataquestio/project-walkthroughs/master/nba_games/nba_games.csv

# Go back to project root
cd ..
```

#### 5. Memory Error

**Error**: `MemoryError` or kernel crashes

**Solution**:
- Reduce `n_estimators` in Random Forest/XGBoost
- Use smaller rolling windows
- Close other applications
- Restart Jupyter kernel

#### 6. XGBoost/LightGBM Installation Issues

**Error**: `Installation failed for xgboost/lightgbm`

**Solution**:
```bash
# On macOS
brew install cmake
pip install xgboost lightgbm

# On Windows
# Download pre-built wheels from:
# https://www.lfd.uci.edu/~gohlke/pythonlibs/

# On Linux
sudo apt-get install cmake
pip install xgboost lightgbm

# If all else fails, notebook will work without these packages
```

## Platform-Specific Instructions

### Windows

```bash
# Use PowerShell or Command Prompt

# Create virtual environment
python -m venv venv

# Activate
venv\Scripts\activate

# Install requirements
pip install -r requirements.txt

# Run Jupyter
jupyter notebook
```

### macOS

```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python 3
brew install python@3.10

# Create virtual environment
python3 -m venv venv

# Activate
source venv/bin/activate

# Install requirements
pip install -r requirements.txt

# Run Jupyter
jupyter notebook
```

### Linux (Ubuntu/Debian)

```bash
# Update system
sudo apt update

# Install Python and pip
sudo apt install python3 python3-pip python3-venv

# Create virtual environment
python3 -m venv venv

# Activate
source venv/bin/activate

# Install requirements
pip install -r requirements.txt

# Run Jupyter
jupyter notebook
```

## Using Google Colab (No Installation Required)

If you don't want to install anything locally:

1. **Open Google Colab**: [colab.research.google.com](https://colab.research.google.com/)

2. **Upload the notebook**:
   - Click **File → Upload notebook**
   - Select `nba_game_prediction.ipynb`

3. **Install packages** (add to first cell):
```python
!pip install xgboost lightgbm
```

4. **Upload data** (or download in notebook):
```python
# The notebook already has auto-download code
# Or upload manually using the Files tab
```

5. **Run all cells**

**Advantages**:
- No local installation needed
- Free GPU access
- Saves to Google Drive

**Disadvantages**:
- Requires internet connection
- Session timeout after inactivity
- Limited storage

## Verifying Installation

Run this script to verify everything is set up correctly:

```python
# verification.py
import sys
print(f"Python version: {sys.version}")

try:
    import pandas as pd
    print(f"✓ pandas {pd.__version__}")
except ImportError:
    print("✗ pandas not installed")

try:
    import numpy as np
    print(f"✓ numpy {np.__version__}")
except ImportError:
    print("✗ numpy not installed")

try:
    import sklearn
    print(f"✓ scikit-learn {sklearn.__version__}")
except ImportError:
    print("✗ scikit-learn not installed")

try:
    import matplotlib
    print(f"✓ matplotlib {matplotlib.__version__}")
except ImportError:
    print("✗ matplotlib not installed")

try:
    import seaborn as sns
    print(f"✓ seaborn {sns.__version__}")
except ImportError:
    print("✗ seaborn not installed")

try:
    import xgboost as xgb
    print(f"✓ xgboost {xgb.__version__}")
except ImportError:
    print("⚠ xgboost not installed (optional)")

try:
    import lightgbm as lgb
    print(f"✓ lightgbm {lgb.__version__}")
except ImportError:
    print("⚠ lightgbm not installed (optional)")

print("\n✓ All required packages are installed!")
```

Run with: `python verification.py`

## Project Structure After Setup

```
nba-game-prediction/
│
├── venv/                        # Virtual environment (don't commit)
│
├── data/                        # Data directory
│   └── nba_games.csv           # Dataset (auto-downloaded)
│
├── models/                      # Created when you run notebook
│   ├── best_model.pkl
│   └── feature_names.pkl
│
├── results/                     # Created when you run notebook
│   ├── test_predictions.csv
│   └── nba_prediction_dashboard.png
│
├── nba_game_prediction.ipynb   # Main notebook
├── requirements.txt             # Dependencies
├── README.md                    # Documentation
├── SETUP.md                     # This file
├── METHODOLOGY.md               # Technical details
├── CONTRIBUTING.md              # Contribution guide
├── LICENSE                      # MIT License
└── .gitignore                  # Git ignore rules
```

## Next Steps

After successful setup:

1. **Run the notebook** start to finish
2. **Explore the results** in the `results/` folder
3. **Experiment** with different features or models
4. **Read** the METHODOLOGY.md for technical details
5. **Contribute** improvements (see CONTRIBUTING.md)

## Performance Expectations

On a typical modern computer:

- **Total runtime**: 2-5 minutes
- **Memory usage**: ~2-4 GB
- **Disk space**: ~500 MB (including virtual environment)

On Google Colab:
- **Total runtime**: 1-3 minutes (with GPU)
- **Free resources**: 12GB RAM, 100GB storage

## Getting Help

If you encounter issues:

1. **Check this guide** for common solutions
2. **Search existing issues** on GitHub
3. **Open a new issue** with:
   - Error message
   - Python version
   - Operating system
   - Steps to reproduce

## Additional Resources

- **Jupyter Documentation**: [jupyter.org/documentation](https://jupyter.org/documentation)
- **Python Virtual Environments**: [docs.python.org/3/tutorial/venv.html](https://docs.python.org/3/tutorial/venv.html)
- **Pandas Documentation**: [pandas.pydata.org](https://pandas.pydata.org/)
- **Scikit-learn Documentation**: [scikit-learn.org](https://scikit-learn.org/)

---

**Happy coding! 🚀**