let video = document.getElementById('webcam');
let canvas = document.getElementById('canvas');
let ctx = canvas.getContext('2d');
let emotionLabel = document.getElementById('emotion-label');
let hamsterImage = document.getElementById('hamster-image');
let emotionName = document.getElementById('emotion-name');

// Request camera access
navigator.mediaDevices.getUserMedia({ 
    video: { width: { ideal: 1280 }, height: { ideal: 720 } } 
})
.then(stream => {
    video.srcObject = stream;
    console.log('Camera access granted');
    
    // Start emotion detection after video is loaded
    video.onloadedmetadata = () => {
        detectEmotion();
    };
})
.catch(err => {
    console.error('Error accessing camera:', err);
    emotionLabel.textContent = 'Camera access denied. Please enable camera permissions.';
});

function detectEmotion() {
    // Set canvas size to match video
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    
    // Draw current video frame to canvas
    ctx.drawImage(video, 0, 0);
    
    // Convert canvas to base64 image
    let imageData = canvas.toDataURL('image/jpeg', 0.8);
    
    // Send to backend for emotion detection
    fetch('/detect_emotion', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ image: imageData })
    })
    .then(response => response.json())
    .then(data => {
        emotionLabel.textContent = 'Emotion: ' + data.emotion;
        emotionName.textContent = data.emotion;
        
        // Update hamster image
        if (data.image_filename) {
            hamsterImage.src = '/hamster_images/' + data.image_filename;
        }
    })
    .catch(err => {
        console.error('Error detecting emotion:', err);
    });
    
    // Run detection every 500ms for smooth updates
    setTimeout(detectEmotion, 500);
}
