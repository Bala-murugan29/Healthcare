from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import joblib
import pandas as pd
import numpy as np
import sys
import os
import jwt
import datetime
from functools import wraps
from models import db, User

# Add rag folder to path to import modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'rag'))
from rag.config import CHROMA_DB_DIR, EMBEDDING_MODEL_NAME, TOP_K_CHUNKS, SIMILARITY_THRESHOLD, GEMMA_BASE_URL, GEMMA_MODEL_NAME
from rag.embeddings.embedder import Embedder
from rag.vector_store.chroma_store import ChromaStore
from rag.retrieval.retriever import Retriever
from rag.llm.gemma_client import GemmaClient
from rag.pipeline.rag_pipeline import RAGPipeline

app = Flask(__name__)
CORS(app)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'postgresql://postgres:password@127.0.0.1:5432/digitalhealthcare')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'super-secret-jwt-key'

db.init_app(app)

with app.app_context():
    try:
        db.create_all()
        print("Database tables initialized successfully.")
    except Exception as e:
        print(f"Warning: Could not connect to database or create tables. Is PostgreSQL running? Error: {e}")

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Token is missing!'}), 401
        
        if token.startswith('Bearer '):
            token = token[7:]
            
        try:
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])
            current_user = User.query.get(data['user_id'])
        except Exception as e:
            return jsonify({'error': 'Token is invalid or expired!'}), 401
            
        return f(current_user, *args, **kwargs)
    return decorated

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Email and password are required'}), 400
        
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'User already exists'}), 409
        
    new_user = User(email=data['email'])
    new_user.set_password(data['password'])
    
    db.session.add(new_user)
    db.session.commit()
    
    return jsonify({'message': 'User created successfully', 'status': 'success'})

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Email and password are required'}), 400
        
    user = User.query.filter_by(email=data['email']).first()
    
    if not user or not user.check_password(data['password']):
        return jsonify({'error': 'Invalid credentials'}), 401
        
    token = jwt.encode({
        'user_id': user.id,
        'email': user.email,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
    }, app.config['SECRET_KEY'], algorithm="HS256")
    
    return jsonify({'token': token, 'status': 'success'})

print("Loading XGBoost model...")
try:
    model_data = joblib.load('health_risk_xgboost_model.joblib')
    model = model_data['model']
    features = model_data['features']
    print("Model loaded successfully.")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None
    features = []

print("Initializing RAG Pipeline...")
try:
    embedder = Embedder(model_name=EMBEDDING_MODEL_NAME)
    chroma_store = ChromaStore(db_dir=CHROMA_DB_DIR)
    retriever = Retriever(
        chroma_store=chroma_store,
        embedder=embedder,
        top_k=TOP_K_CHUNKS,
        similarity_threshold=SIMILARITY_THRESHOLD
    )
    llm_client = GemmaClient(base_url=GEMMA_BASE_URL, model_name=GEMMA_MODEL_NAME)
    rag_pipeline = RAGPipeline(retriever=retriever, llm_client=llm_client)
    print("RAG Pipeline initialized successfully.")
except Exception as e:
    print(f"Error initializing RAG: {e}")
    rag_pipeline = None

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({"error": "Model failed to load."}), 500
        
    try:
        data = request.json
        
        # Initialize a dictionary with all features set to 0
        input_data = {feat: 0.0 for feat in features}
        
        # 1. Map continuous features directly
        continuous_features = [
            'steps', 'resting_heart_rate', 'avg_heart_rate', 'sleep_hours', 
            'sleep_quality_score', 'exercise_minutes', 'calories_intake', 
            'calories_burned', 'sugar_intake_g', 'water_intake_ml', 'stress_level', 
            'systolic_bp', 'diastolic_bp', 'weight_kg', 'age', 'height_cm', 
            'weight_kg_baseline', 'bmi_baseline', 'family_history_diabetes', 
            'family_history_heart_disease'
        ]
        
        for feat in continuous_features:
            if feat in data:
                input_data[feat] = float(data[feat])
                
        # 2. Map categorical features to one-hot columns
        if 'gender' in data:
            col_name = f"gender_{data['gender']}"
            if col_name in features:
                input_data[col_name] = 1.0
                
        if 'smoking_status' in data:
            col_name = f"smoking_status_{data['smoking_status']}"
            if col_name in features:
                input_data[col_name] = 1.0
                
        if 'alcohol_use' in data:
            col_name = f"alcohol_use_{data['alcohol_use']}"
            if col_name in features:
                input_data[col_name] = 1.0
                
        if 'baseline_activity_level' in data:
            col_name = f"baseline_activity_level_{data['baseline_activity_level']}"
            if col_name in features:
                input_data[col_name] = 1.0
        
        # Create dataframe
        df = pd.DataFrame([input_data])
        
        # Ensure column order matches the training features
        df = df[features]
        
        # Predict
        print(f"\n--- NEW PREDICTION REQUEST ---")
        print(f"Feeding the following features to the XGBoost model:")
        print(df.to_string(index=False))
        
        prediction = model.predict(df)[0]
        
        print(f"-> Model returned raw score: {prediction}")
        print(f"------------------------------\n")
        
        # Determine category based on score
        category = "Low"
        if prediction > 66:
            category = "High"
        elif prediction > 33:
            category = "Moderate"
            
        return jsonify({
            "risk_score": float(prediction),
            "risk_category": category,
            "status": "success"
        })
        
    except Exception as e:
        print(f"Prediction error: {e}")
        return jsonify({"error": str(e)}), 400

@app.route('/chat', methods=['POST'])
def chat():
    if rag_pipeline is None:
        return jsonify({"error": "RAG Pipeline is not initialized."}), 500
        
    try:
        data = request.json
        question = data.get('question')
        user_profile = data.get('user_profile', {})
        prediction = data.get('prediction', {})
        
        if not question:
            return jsonify({"error": "Question is required."}), 400
            
        # Mock SHAP explanation for now since the XGBoost model doesn't compute it currently
        shap_explanation = ["High BMI", "Sedentary Lifestyle"]
        
        print(f"Processing RAG chat for question: {question}")
        response = rag_pipeline.answer_question(
            question=question,
            user_profile=user_profile,
            prediction=prediction,
            shap_explanation=shap_explanation
        )
        
        # Clean up internal keys before sending to frontend
        if '_retrieved_chunks' in response:
            del response['_retrieved_chunks']
            
        return jsonify(response)
        
    except Exception as e:
        print(f"Chat error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000, use_reloader=False)
