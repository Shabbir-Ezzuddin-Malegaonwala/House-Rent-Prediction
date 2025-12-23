from flask import Flask, request, render_template
import pandas as pd
import pickle
import os

# Initialize Flask application
app = Flask(__name__)

def estimate_rent(property_data):
    """
    Estimate house rent using ensemble regression model
    
    Args:
        property_data (DataFrame): Property details
    
    Returns:
        str: Formatted rent estimation
    """
    try:
        # Load trained models
        transformer_path = os.path.join(os.path.dirname(__file__), "coltransformer.pkl")
        model_path = os.path.join(os.path.dirname(__file__), "logmodel.pkl")
        
        column_transformer = pickle.load(open(transformer_path, "rb"))
        regression_model = pickle.load(open(model_path, "rb"))
        
        # Transform and predict
        transformed_data = column_transformer.fit_transform(property_data)
        predicted_rent = regression_model.predict(transformed_data)[0]

        return f"💰 Estimated Monthly Rent: ₹{round(predicted_rent, 2):,} 🏠"
    
    except Exception as e:
        return f"Error in estimation: {str(e)}"

@app.route("/")
def home():
    """Render the home page"""
    return render_template("home.html")

@app.route("/predict", methods=["POST"])
def calculate_rent():
    """Process property data and return rent estimation"""
    try:
        # Extract property details from form
        bhk_count = int(request.form.get("BHK"))
        property_size = int(request.form.get("Size"))
        floor_number = int(request.form.get("Floor"))
        city_name = request.form.get("City")
        furnish_status = request.form.get("Furnishing Status")
        bathroom_count = int(request.form.get("Bathroom"))
        contact_point = request.form.get("Point of Contact")
        
        # Create DataFrame with property information
        property_df = pd.DataFrame(
            data=[[bhk_count, property_size, floor_number, city_name, furnish_status, bathroom_count, contact_point]],
            columns=['BHK', 'Size', 'Floor', 'City', 'Furnishing Status', 'Bathroom', 'Point of Contact']
        )
        
        # Get rent estimation
        result = estimate_rent(property_df)
        return render_template("display.html", data=result)
    
    except Exception as e:
        error_msg = f"An error occurred: {str(e)}"
        return render_template("display.html", data=error_msg)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5003)
