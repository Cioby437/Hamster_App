from flask import Flask, render_template, request, jsonify, send_file
import cv2
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, Flatten, Conv2D, MaxPooling2D
import base64
import os
import glob
import os.path
from pathlib import Path

app = Flask(__name__, static_folder='static')

# Get the base directory for finding model and cascade files
BASE_DIR = Path(__file__).parent.parent

# Load the trained model
model = Sequential()
model.add(Conv2D(32, kernel_size=(3, 3), activation='relu', input_shape=(48, 48, 1)))
model.add(Conv2D(64, kernel_size=(3, 3), activation='relu'))
model.add(MaxPooling2D(pool_size=(2, 2)))
model.add(Dropout(0.25))
model.add(Conv2D(128, kernel_size=(3, 3), activation='relu'))
model.add(MaxPooling2D(pool_size=(2, 2)))
model.add(Conv2D(128, kernel_size=(3, 3), activation='relu'))
model.add(MaxPooling2D(pool_size=(2, 2)))
model.add(Dropout(0.25))
model.add(Flatten())
model.add(Dense(1024, activation='relu'))
model.add(Dropout(0.5))
model.add(Dense(7, activation='softmax'))

model.load_weights(str(BASE_DIR / 'Emotion-detection-master' / 'src' / 'model.h5'))

# Load cascade classifier
facecasc = cv2.CascadeClassifier(str(BASE_DIR / 'Emotion-detection-master' / 'src' / 'haarcascade_frontalface_default.xml'))

# Emotion dictionary
emotion_dict = {0: "Angry", 1: "Disgusted", 2: "Fearful", 3: "Happy", 4: "Neutral", 5: "Sad", 6: "Surprised"}

# Load hamster images
emotion_images = {}
hamster_path = BASE_DIR / 'Emotion-detection-master' / 'hamster_images'
for emotion in emotion_dict.values():
    image_files = glob.glob(str(hamster_path / f'{emotion}.*'))
    if image_files:
        # Store just the filename
        emotion_images[emotion] = os.path.basename(image_files[0])
    else:
        emotion_images[emotion] = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/detect_emotion', methods=['POST'])
def detect_emotion():
    # Get image data from request
    data = request.json['image']
    
    # Decode base64 image
    image_data = base64.b64decode(data.split(',')[1])
    nparr = np.frombuffer(image_data, np.uint8)
    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Detect faces
    faces = facecasc.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)
    
    emotion = "Neutral"
    
    # Process each face
    for (x, y, w, h) in faces:
        roi_gray = gray[y:y + h, x:x + w]
        cropped_img = np.expand_dims(np.expand_dims(cv2.resize(roi_gray, (48, 48)), -1), 0)
        
        # Predict emotion
        prediction = model.predict(cropped_img, verbose=0)
        emotion_idx = int(np.argmax(prediction))
        emotion = emotion_dict[emotion_idx]
        break  # Only process first face
    
    # Get image filename for emotion
    image_filename = emotion_images.get(emotion)
    
    return jsonify({
        'emotion': emotion,
        'image_filename': image_filename
    })

@app.route('/hamster_images/<filename>')
def get_hamster_image(filename):
    """Serve hamster images from the main project folder"""
    hamster_path = BASE_DIR / 'Emotion-detection-master' / 'hamster_images' / filename
    if os.path.exists(hamster_path):
        return send_file(hamster_path)
    return '', 404

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
