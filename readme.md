Smart Recycle System
Overview Industrial dashboard for automated waste classification. Uses deep learning to categorize materials into 12 classes. Flags hazardous items to prevent contamination.

Directory Structure

analysis images/: Sample images for testing.

models/: Saved model files.

report/: Project documentation.

training/: Training scripts.

how to run.txt: Quick start instructions.

interface.py: Main application.

Features

Real-time Classification: Identifies waste materials using a Convolutional Neural Network.

Industrial Dashboard: Displays facility status and metrics.

Contamination Control: Flags hazardous inputs (Battery, Biological, Trash).

Sorting Logic: Routes materials based on purity standards.

Tech Stack

Python 3.x

Streamlit

TensorFlow/Keras

NumPy

Pillow (PIL)

Model Architecture Project uses two modeling approaches:

Custom CNN: Trained from scratch.

MobileNetV2: Transfer learning model (Active).

Classes

Battery (Hazard)

Biological (Hazard)

Brown Glass

Cardboard

Clothes

Green Glass

Metal

Paper

Plastic

Shoes

Trash (Hazard)

White Glass

Installation

Install Dependencies Run this command: pip install streamlit tensorflow numpy pillow

Model Configuration Place mobilenet_garbage_model.h5 in the main directory.

Run Application Execute: streamlit run interface.py

Access Dashboard Open the provided local URL in your browser.