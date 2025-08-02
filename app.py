
import gradio as gr
import joblib
import numpy as np

model = joblib.load("model.pkl")

def predict_price(OverallQual, GrLivArea, GarageCars, TotalBsmtSF, FullBath, YearBuilt):
    input_data = np.array([[OverallQual, GrLivArea, GarageCars, TotalBsmtSF, FullBath, YearBuilt]])
    prediction = model.predict(input_data)[0]
    return f"Estimated House Price: ${prediction:,.2f}"

iface = gr.Interface(
    fn=predict_price,
    inputs=[
        gr.Slider(1, 10, step=1, label="Overall Quality"),
        gr.Number(label="Living Area (sq ft)"),
        gr.Slider(0, 4, step=1, label="Garage Cars"),
        gr.Number(label="Total Basement SF"),
        gr.Slider(0, 4, step=1, label="Full Bathrooms"),
        gr.Number(label="Year Built"),
    ],
    outputs=gr.Text(label="Predicted Sale Price"),
    title="🏠 House Price Predictor",
    description="Estimate house prices based on key features.",
)

if __name__ == "__main__":
    iface.launch()
