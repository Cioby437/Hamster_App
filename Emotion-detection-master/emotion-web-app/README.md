# Hamster Emotion Detection Web App

A web-based version of the emotion detection system that runs in your browser!

## Setup

1. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

2. **Create a symlink to hamster images** (run from the emotion-web-app folder):
   ```powershell
   # On Windows, you can copy the hamster_images folder instead:
   Copy-Item -Path ..\Emotion-detection-master\hamster_images -Destination static\ -Recurse
   ```

3. **Run the Flask app:**
   ```powershell
   python app.py
   ```

4. **Open in browser:**
   - Navigate to `http://localhost:5000`
   - Allow camera access when prompted

## Features

- Real-time webcam feed with emotion detection
- Displays corresponding hamster image based on detected emotion
- Responsive design that works on different screen sizes
- Smooth 500ms detection updates

## How to Use

1. Point your webcam at your face
2. The app will detect your emotion and display a matching hamster
3. Press 'Q' in the Flask terminal to stop the server, or close the browser

## Notes

- The app processes frames every 500ms for a good balance between accuracy and performance
- Make sure your hamster images are in the `../Emotion-detection-master/hamster_images/` folder
- Images should be named: Angry, Disgusted, Fearful, Happy, Neutral, Sad, Surprised (with .png or .jpg extension)
