🏠 House Price Prediction App
This project is an end-to-end Machine Learning application that predicts house prices based on key features like area, quality, number of bathrooms, and more. Built using XGBoost for training and deployed with Gradio, this app provides real-time house price predictions through a user-friendly interface.

🔍 Overview
Problem: Predict the sale price of residential houses using historical data.

Model: XGBoost Regressor

Deployment: Gradio Interface

Platform Ready: Hugging Face Spaces / Local deployment

📊 Features Used for Prediction
OverallQual – Overall material and finish quality

GrLivArea – Above ground living area (sq ft)

GarageCars – Number of cars in garage

TotalBsmtSF – Total basement area (sq ft)

FullBath – Number of full bathrooms

YearBuilt – Year the house was built

🚀 How It Works
Load the pre-trained model (model.pkl)

Input house features via sliders or number fields

Model predicts the estimated price in real-time

Result is shown in a clean interface using Gradio

🧠 Tech Stack
Python

XGBoost – For regression modeling

Gradio – For creating the interactive web UI

Joblib – For model serialization

Pandas/Numpy – For data handling

🛠️ Installation & Usage
bash
Copy
Edit
# Clone the repo
git clone https://github.com/yourusername/house-price-prediction-app.git
cd house-price-prediction-app

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
🌐 Demo
Coming Soon on Hugging Face Spaces
Or run locally using the command above!

📁 Files in the Repository
File	Description
app.py	Main Gradio app with UI
model.pkl	Trained XGBoost model
requirements.txt	Python dependencies for the app
train.csv (optional)	Source data used to train the model

💡 Future Improvements
Add more features (e.g., neighborhood, exterior quality)

Improve model performance using hyperparameter tuning

Deploy to cloud (Streamlit Cloud, Hugging Face, etc.)
🙋‍♂️ Author
Sangh Priya Gautam
