# Cat Color Type Predictor

A machine learning application that predicts whether a cat is light or dark colored based on its breed, age, and weight using a Decision Tree classifier.

## Description

This project demonstrates basic machine learning concepts including data preprocessing, categorical encoding, model training, and prediction. The model simplifies cat colors into two categories (Light and Dark) and uses features like breed, age, and weight to make predictions.

## Features

- Loads and preprocesses cat dataset
- Encodes categorical data (breeds and color types)
- Trains a Decision Tree classifier
- Evaluates model accuracy
- Provides interactive user input for predictions
- Handles input validation and error checking

## Requirements

- Python 3.x
- pandas
- scikit-learn

## Installation

1. Ensure Python 3.x is installed on your system.
2. Install required packages:
   `
   pip install pandas scikit-learn
   `
3. Place the cats_dataset.csv file in the same directory as Main.py.

## Usage

1. Run the script:
   `
   python Main.py
   `

2. The program will display model accuracy and available input options.

3. Enter the requested information when prompted:
   - Breed (from the listed available breeds)
   - Age in years (within the valid range)
   - Weight in kg (within the valid range)

4. The program will output the predicted color type (Light or Dark).

## Dataset

The cats_dataset.csv file should contain columns for:
- Breed
- Age (Years)
- Weight (kg)
- Color

The script simplifies colors into Light and Dark categories for binary classification.

## How It Works

1. **Data Loading**: Reads the CSV dataset using pandas.
2. **Data Simplification**: Reduces color categories to Light/Dark.
3. **Encoding**: Converts categorical data to numeric using LabelEncoder.
4. **Model Training**: Splits data and trains a Decision Tree classifier.
5. **Prediction**: Takes user input, encodes it, and makes predictions.
6. **Output**: Displays the predicted color type.

## Troubleshooting

- Ensure cats_dataset.csv is in the same directory as the script.
- Check that all required packages are installed.
- Verify input values are within the displayed valid ranges.
- Breed names are case-insensitive but must match available breeds exactly.