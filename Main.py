# ==============================
# IMPORTS
# ==============================

# Import pandas to read and manipulate the dataset (like working with Excel tables)
import pandas as pd

# LabelEncoder converts text values (like "Black", "White") into numbers for the model
from sklearn.preprocessing import LabelEncoder

# Used to split the dataset into training data and testing data
from sklearn.model_selection import train_test_split

# Decision Tree model (required machine learning algorithm for this assignment)
from sklearn.tree import DecisionTreeClassifier

# Used to evaluate how accurate the model is
from sklearn.metrics import accuracy_score


# ==============================
# INTRO (USER EXPERIENCE)
# ==============================


# Program name
print("🐱 CAT COLOR TYPE  🐱")

# Formatting line
print("====================================")

# Explain what the AI does
print("Predicts if a cat is LIGHT or DARK colored")

# Closing formatting line
print("====================================\n")


# ==============================
# LOAD DATA
# ==============================

# Load the dataset from a CSV file into a DataFrame
# NOTE: The file must be in the same folder as this Python script
data = pd.read_csv("cats_dataset.csv")


# ==============================
# SIMPLIFY TARGET (KEY FIX)
# ==============================

# i reduce many color categories into just TWO:
# Light colors and Dark colors
# This makes the problem easier for the model to learn

# List of colors considered "light"
light_colors = ["White", "Cream", "Light Gray", "Beige"]

# List of colors considered "dark"
dark_colors = ["Black", "Brown", "Dark Gray"]

# Function to convert a color into "Light" or "Dark"
def simplify_color(color):
    # If the color is in the light list, return "Light"
    if color in light_colors:
        return "Light"
    else:
        # Otherwise, classify it as "Dark"
        return "Dark"

# Apply the function to every row in the "Color" column
# This creates a new column called "ColorType"
data["ColorType"] = data["Color"].apply(simplify_color)


# ==============================
# ENCODE DATA
# ==============================

# Create encoders to convert text into numbers
breed_encoder = LabelEncoder()       # for Breed column
color_type_encoder = LabelEncoder()  # for Light/Dark target

# Convert Breed text into numeric values
data["Breed"] = breed_encoder.fit_transform(data["Breed"])

# Convert Light/Dark labels into numbers (0 and 1)
data["ColorType"] = color_type_encoder.fit_transform(data["ColorType"])


# ==============================
# FEATURES + TARGET
# ==============================

# Features (X) are the inputs used to make predictions
# These include:
# - Breed (encoded)
# - Age (numeric)
# - Weight (numeric)
X = data[["Breed", "Age (Years)", "Weight (kg)"]]

# Target (y) is what we want to predict
# In this case: Light (0) or Dark (1)
y = data["ColorType"]


# ==============================
# SPLIT DATA
# ==============================

# Split dataset into:
# - 80% training data (used to teach the model)
# - 20% testing data (used to evaluate the model)
# random_state ensures consistent results every run
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# ==============================
# MODEL CREATION
# ==============================

# Create the Decision Tree model
# max_depth limits how complex the tree can get (helps avoid overfitting)
model = DecisionTreeClassifier(max_depth=5)


# ==============================
# TRAIN MODEL
# ==============================

# Train the model using the training data
# The model learns patterns from X_train and y_train
model.fit(X_train, y_train)


# ==============================
# TEST MODEL
# ==============================

# Use the trained model to predict values for the test data
predictions = model.predict(X_test)

# Compare predictions with actual values to calculate accuracy
accuracy = accuracy_score(y_test, predictions)

# Print the model's accuracy as a percentage
print(f"Model Accuracy: {accuracy * 100:.2f}%\n")



# ==============================
# USER INPUT SECTION 
# ==============================

try:
    # Show valid breeds
    print("\nAvailable breeds:", list(breed_encoder.classes_))

    # Show valid age range
    min_age = data["Age (Years)"].min()
    max_age = data["Age (Years)"].max()
    print(f"Valid age range: {min_age} - {max_age}")

    # Show valid weight range
    min_weight = data["Weight (kg)"].min()
    max_weight = data["Weight (kg)"].max()
    print(f"Valid weight range: {min_weight} - {max_weight}\n")

    # Get user inputs
    user_breed = input("Enter breed: ").strip()
    user_age = float(input("Enter age: "))
    user_weight = float(input("Enter weight: "))

    # Fix capitalization issue (makes input user-friendly)
    user_breed = user_breed.title()

    # Check if breed exists
    if user_breed not in breed_encoder.classes_:
        raise ValueError("Breed not found in dataset.")

    # Check age range
    if not (min_age <= user_age <= max_age):
        raise ValueError("Age out of range.")

    # Check weight range
    if not (min_weight <= user_weight <= max_weight):
        raise ValueError("Weight out of range.")

    # Encode breed
    user_breed_encoded = breed_encoder.transform([user_breed])[0]

    # Prepare input
    user_data = [[user_breed_encoded, user_age, user_weight]]

    # Predict
    prediction = model.predict(user_data)

    # Convert result back to text
    result = color_type_encoder.inverse_transform(prediction)

    print("\n====================================")
    print(f"🤖 Prediction: {result[0]} colored cat")
    print("====================================")

except Exception as e:
    print("\n❌ Error:", e)
    print("Please follow the input ranges and listed values.")
# If user enters invalid data, this block runs instead of crashing
except:
    print("Invalid input. Please enter values that exist in the dataset.")