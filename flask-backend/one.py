from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
# --- Import the Google GenAI SDK ---
from google import genai
from google.genai.errors import APIError

# Load environment variables from .env file
load_dotenv()

# We'll use the same environment variable name the user provided, 
# but for the Gemini API key.
GEMINI_API_KEY = os.getenv("PROJECT_API_KEY") 

app = Flask(__name__)
# Enable CORS for communication with the React frontend
CORS(app) 

# --- Initialize Gemini Client ---
try:
    if not GEMINI_API_KEY:
        raise ValueError("PROJECT_API_KEY environment variable not set.")
        
    # Initialize the Gemini client
    client = genai.Client(api_key=GEMINI_API_KEY)
    
except ValueError as e:
    print(f"Configuration Error: {e}")
    client = None # Set client to None if initialization fails

@app.route("/")
def hello_world():
    # Simple check to see if the API key was loaded
    status = "ready" if client else "API Key Missing/Client Failed to Initialize"
    return f"<p>Hello, World! Backend Status: {status}</p>"

@app.route("/generate-recipe", methods=["POST"])
def generate_recipe():
    if not client:
        return jsonify({"error": "API Client not initialized. Check your PROJECT_API_KEY."}), 500

    # Step 1: Get ingredients from React
    data = request.get_json()
    ingredients = data.get("ingredients", [])
    
    if not ingredients:
        return jsonify({"error": "No ingredients provided."}), 400
        
    # Step 2: Create prompt for Gemini
    # Ensure the prompt is clear for the language model
    prompt = (
        f"You are a master chef. Generate a detailed, easy-to-follow recipe using ONLY the following ingredients: {', '.join(ingredients)}. "
        "The response MUST include a 'Title', a clearly formatted 'Ingredients List', and 'Step-by-Step Instructions'."
    )
    
    try:
        # Step 3: Call the Gemini API
        # Using gemini-2.5-flash for a fast and capable generation
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        
        # Step 4: Extract recipe from response
        # The generated text is found in the response.text attribute
        recipe = response.text
        
        # Step 5: Send back to React
        return jsonify({"recipe": recipe})

    except APIError as e:
        print(f"Gemini API Error: {e}")
        return jsonify({"error": f"An error occurred while calling the Gemini API: {str(e)}"}), 500
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return jsonify({"error": f"An unexpected server error occurred: {str(e)}"}), 500

if __name__ == "__main__":
    # Ensure you have the `pip install Flask Flask-Cors python-dotenv google-genai` installed
    # Run with `python app.py`
    app.run(debug=True, port=5000)