import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
import os
import time

# --- 1. INDUSTRIAL PAGE CONFIGURATION ---
st.set_page_config(
    page_title="EcoSort Industrial Panel",
    page_icon="🏭",
    layout="wide", # WIDE layout makes it look like a dashboard
    initial_sidebar_state="expanded"
)

# --- 2. LOAD MODEL ---
@st.cache_resource
def load_model():
    # Look for model in 'models' subfolder
    current_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(current_dir, "mobilenet_garbage_model.h5")

    if not os.path.exists(model_path):
        return None, model_path
    
    model = tf.keras.models.load_model(model_path)
    return model, model_path

model, model_path = load_model()

# --- 3. DEFINE INDUSTRIAL CLASSES ---
garbage_classes = {
    0: 'Battery', 1: 'Biological', 2: 'Brown Glass', 3: 'Cardboard', 
    4: 'Clothes', 5: 'Green Glass', 6: 'Metal', 7: 'Paper', 
    8: 'Plastic', 9: 'Shoes', 10: 'Trash', 11: 'White Glass'
}

# "Contamination" List
hazards = ['Battery', 'Biological', 'Trash']

# --- 4. PREDICTION FUNCTION ---
def predict_material(img):
    img_resized = img.resize((150, 150))
    img_array = np.array(img_resized) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    
    predictions = model.predict(img_array)
    pred_idx = np.argmax(predictions)
    confidence = np.max(predictions) * 100
    label = garbage_classes.get(pred_idx, "Unknown")
    
    return label, confidence

# --- 5. INDUSTRIAL DASHBOARD UI ---

# ERROR HANDLING
if model is None:
    st.error("❌ SYSTEM ERROR: AI Model Offline")
    st.warning(f"File missing: {model_path}")
    st.stop()

# SIDEBAR: FACILITY STATS (Fake data for "Rich" look)
with st.sidebar:
    st.title("🏭 Facility Status")
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    col1.metric("Belt Speed", "1.2 m/s", "0.1m/s")
    col2.metric("Load", "85%", "-2%")
    
    st.markdown("### 📊 Daily Throughput")
    st.progress(78) # Fake progress bar
    st.caption("78% of Daily Quota Processed")
    
    st.markdown("---")
    st.info("**Active Model:** MobileNetV2-Quantized")
    st.caption("System ID: ECS-9000-X")

# MAIN PANEL
st.title("♻️ EcoSort | Material Analysis Unit")
st.markdown("### **Conveyor Line A - Quality Control Feed**")

# Layout: Left column for image, Right column for analysis
col_img, col_data = st.columns([1, 1])

with col_img:
    st.write(" **Input Feed Source:**")
    uploaded_file = st.file_uploader("Drop conveyor sample here...", type=["jpg", "png", "jpeg"])
    
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption='High-Res Optical Scan', use_container_width=True)

with col_data:
    st.write(" **Spectro-Visual Analysis:**")
    
    if uploaded_file:
        # Simulate "Processing" with a visual loading bar
        with st.spinner('Calibrating sensors...'):
            time.sleep(1) # Fake delay for effect
        
        # Real Prediction
        label, conf = predict_material(image)
        
        # INDUSTRIAL DISPLAY CARDS
        st.markdown("---")
        st.metric(label="DETECTED MATERIAL", value=label.upper())
        st.metric(label="AI CONFIDENCE", value=f"{conf:.2f}%")
        
        st.markdown("---")
        
        # LOGIC: SORTING GATE
        if label in hazards:
            st.error("⛔ **REJECTED: CONTAMINATION ALERT**")
            st.markdown(f"**Action:** Divert to Incinerator.")
            st.markdown(f"**Reason:** {label} is non-recyclable/hazardous.")
        else:
            st.success("✅ **ACCEPTED: RECYCLABLE**")
            st.markdown(f"**Action:** Sort to Bin #{label[0]}") # Fake bin number logic
            st.markdown("**Reason:** Material meets purity standards.")

    else:
        # Placeholder when no image is uploaded
        st.info("Waiting for material input stream...")
        st.markdown("*System Standby...*")

# Footer
st.markdown("---")
st.caption("EcoSort Industrial Systems v2.4 | Authorized Personnel Only")