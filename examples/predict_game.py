"""
NBA Game Prediction Script
==========================

This script demonstrates how to use a trained model to predict game outcomes.

Usage:
    python predict_game.py --model models/best_model.pkl --features features.json
    python predict_game.py --interactive
"""

import pickle
import numpy as np
import pandas as pd
import argparse
import json
from pathlib import Path


def load_model(model_path='models/best_model.pkl', features_path='models/feature_names.pkl'):
    """Load trained model and feature names."""
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    
    with open(features_path, 'rb') as f:
        feature_names = pickle.load(f)
    
    return model, feature_names


def predict_game(model, feature_names, game_features):
    """
    Make a prediction for a single game.
    
    Parameters:
    -----------
    model : trained model
        The ML model to use for prediction
    feature_names : list
        List of feature names in correct order
    game_features : dict
        Dictionary of feature values
    
    Returns:
    --------
    dict : Prediction results
    """
    # Prepare features in correct order
    try:
        X = np.array([game_features[f] for f in feature_names]).reshape(1, -1)
    except KeyError as e:
        raise ValueError(f"Missing required feature: {e}")
    
    # Make prediction
    prediction = model.predict(X)[0]
    probability = model.predict_proba(X)[0, 1]
    
    # Prepare results
    result = {
        'prediction': 'Win' if prediction == 1 else 'Loss',
        'win_probability': probability,
        'loss_probability': 1 - probability,
        'confidence': max(probability, 1 - probability)
    }
    
    return result


def get_sample_features():
    """Return sample feature values for demonstration."""
    return {
        # Rolling statistics (last 5 games)
        'pts_roll_5': 112.4,
        'fg_pct_roll_5': 0.468,
        'fg3_pct_roll_5': 0.365,
        'ft_pct_roll_5': 0.789,
        'ast_roll_5': 24.6,
        'trb_roll_5': 45.2,
        'stl_roll_5': 7.8,
        'blk_roll_5': 5.2,
        'tov_roll_5': 13.4,
        
        # Rolling statistics (last 10 games)
        'pts_roll_10': 110.8,
        'fg_pct_roll_10': 0.462,
        'fg3_pct_roll_10': 0.358,
        'ft_pct_roll_10': 0.782,
        'ast_roll_10': 24.1,
        'trb_roll_10': 44.8,
        'stl_roll_10': 7.6,
        'blk_roll_10': 5.0,
        'tov_roll_10': 13.8,
        
        # Momentum features
        'win_streak': 3,  # Currently on 3-game win streak
        'form_last_5': 4,  # 4 wins in last 5 games
        
        # Context
        'rest_days': 2,  # 2 days rest since last game
        'is_home': 1,  # Playing at home
        'h2h_win_pct': 0.667,  # 2-1 against this opponent this season
        'cumulative_win_pct': 0.625,  # 50-30 record this season
        'month': 3,  # March
        'day_of_week': 2  # Wednesday
    }


def interactive_prediction():
    """Interactive mode for entering feature values."""
    print("\n" + "="*60)
    print("NBA GAME PREDICTION - Interactive Mode")
    print("="*60)
    
    # Load model
    try:
        model, feature_names = load_model()
        print(f"\n✓ Model loaded successfully")
        print(f"✓ Model type: {type(model).__name__}")
        print(f"✓ Features required: {len(feature_names)}")
    except FileNotFoundError:
        print("\n✗ Error: Model files not found. Please train the model first.")
        return
    
    # Get input method
    print("\nInput options:")
    print("1. Use sample features (demo)")
    print("2. Enter features manually")
    print("3. Load from JSON file")
    
    choice = input("\nSelect option (1-3): ").strip()
    
    if choice == '1':
        game_features = get_sample_features()
        print("\n✓ Using sample features")
    
    elif choice == '2':
        print("\nEnter feature values (or press Enter for default):")
        game_features = {}
        sample = get_sample_features()
        
        for feature in feature_names:
            default = sample.get(feature, 0)
            value = input(f"{feature} [{default}]: ").strip()
            game_features[feature] = float(value) if value else default
    
    elif choice == '3':
        filename = input("\nEnter JSON filename: ").strip()
        try:
            with open(filename, 'r') as f:
                game_features = json.load(f)
            print(f"✓ Loaded features from {filename}")
        except FileNotFoundError:
            print(f"✗ File not found: {filename}")
            return
    
    else:
        print("Invalid option")
        return
    
    # Make prediction
    print("\n" + "-"*60)
    print("Making prediction...")
    print("-"*60)
    
    try:
        result = predict_game(model, feature_names, game_features)
        
        # Display results
        print(f"\n🎯 PREDICTION: {result['prediction']}")
        print(f"\n📊 Probabilities:")
        print(f"   Win:  {result['win_probability']:.1%}")
        print(f"   Loss: {result['loss_probability']:.1%}")
        print(f"\n💪 Confidence: {result['confidence']:.1%}")
        
        # Betting recommendation
        print(f"\n💰 Betting Recommendation:")
        if result['confidence'] > 0.60:
            print(f"   ✓ STRONG - High confidence prediction")
        elif result['confidence'] > 0.55:
            print(f"   ✓ MODERATE - Decent confidence")
        else:
            print(f"   ⚠ WEAK - Low confidence, avoid betting")
        
        # Key features (if available)
        print(f"\n📈 Key Factors:")
        print(f"   Recent Form: {game_features.get('form_last_5', 'N/A')}/5 wins")
        print(f"   Win Streak: {game_features.get('win_streak', 'N/A')}")
        print(f"   Home Game: {'Yes' if game_features.get('is_home', 0) == 1 else 'No'}")
        print(f"   Season Record: {game_features.get('cumulative_win_pct', 0):.1%}")
        print(f"   Rest Days: {game_features.get('rest_days', 'N/A')}")
        
    except Exception as e:
        print(f"\n✗ Error making prediction: {e}")
    
    print("\n" + "="*60)


def batch_prediction(features_file, output_file=None):
    """Predict multiple games from a CSV or JSON file."""
    print(f"\nLoading features from {features_file}...")
    
    # Load model
    model, feature_names = load_model()
    
    # Load features
    if features_file.endswith('.csv'):
        df = pd.read_csv(features_file)
        games = df.to_dict('records')
    elif features_file.endswith('.json'):
        with open(features_file, 'r') as f:
            games = json.load(f)
    else:
        raise ValueError("File must be CSV or JSON")
    
    # Make predictions
    results = []
    for i, game_features in enumerate(games):
        try:
            result = predict_game(model, feature_names, game_features)
            result['game_id'] = i + 1
            results.append(result)
            print(f"Game {i+1}: {result['prediction']} ({result['confidence']:.1%})")
        except Exception as e:
            print(f"Game {i+1}: Error - {e}")
    
    # Save results
    if output_file:
        results_df = pd.DataFrame(results)
        results_df.to_csv(output_file, index=False)
        print(f"\n✓ Results saved to {output_file}")
    
    return results


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Predict NBA game outcomes using trained model'
    )
    
    parser.add_argument(
        '--model',
        default='models/best_model.pkl',
        help='Path to trained model file'
    )
    
    parser.add_argument(
        '--features',
        help='Path to features JSON file'
    )
    
    parser.add_argument(
        '--interactive',
        action='store_true',
        help='Run in interactive mode'
    )
    
    parser.add_argument(
        '--batch',
        help='Path to CSV/JSON file with multiple games'
    )
    
    parser.add_argument(
        '--output',
        help='Output file for batch predictions'
    )
    
    parser.add_argument(
        '--sample',
        action='store_true',
        help='Show sample feature format'
    )
    
    args = parser.parse_args()
    
    # Show sample format
    if args.sample:
        print("\nSample feature format (JSON):")
        print(json.dumps(get_sample_features(), indent=2))
        return
    
    # Interactive mode
    if args.interactive:
        interactive_prediction()
        return
    
    # Batch prediction
    if args.batch:
        batch_prediction(args.batch, args.output)
        return
    
    # Single prediction from file
    if args.features:
        model, feature_names = load_model(args.model)
        
        with open(args.features, 'r') as f:
            game_features = json.load(f)
        
        result = predict_game(model, feature_names, game_features)
        
        print(f"\n{'='*60}")
        print(f"PREDICTION: {result['prediction']}")
        print(f"Win Probability: {result['win_probability']:.1%}")
        print(f"Confidence: {result['confidence']:.1%}")
        print(f"{'='*60}\n")
        
        return
    
    # No arguments - show help
    parser.print_help()


if __name__ == '__main__':
    main()


# Example usage in Python script:
"""
from predict_game import load_model, predict_game, get_sample_features

# Load model
model, feature_names = load_model()

# Get sample features (or create your own)
game_features = get_sample_features()

# Modify features
game_features['is_home'] = 1  # Home game
game_features['win_streak'] = 5  # 5-game win streak
game_features['rest_days'] = 3  # 3 days rest

# Make prediction
result = predict_game(model, feature_names, game_features)

print(f"Prediction: {result['prediction']}")
print(f"Confidence: {result['confidence']:.1%}")
"""