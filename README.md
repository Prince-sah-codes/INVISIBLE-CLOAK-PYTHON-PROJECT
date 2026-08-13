# Invisible Cloak Python Project

## Description
This project implements an invisible cloak effect using computer vision techniques in Python. It uses background subtraction and color-based segmentation to create the illusion of invisibility by replacing a colored cloth with the background video feed.

## Features
- Real-time video processing using OpenCV
- Color-based object detection
- Morphological operations for image enhancement
- Background replacement technique
- Smooth and efficient invisibility effect

## Requirements
- Python 3.x
- OpenCV (cv2)
- NumPy

## Installation
```bash
pip install opencv-python numpy
```

## Usage
Run the script:
```bash
python invisible_cloak.py
```

### Controls
- Press 'q' to quit the application
- Press 'r' to reset the background

## How It Works
1. Captures video from the webcam
2. Converts frames to HSV color space
3. Creates a mask for the colored cloth (typically red/blue)
4. Applies morphological operations to refine the mask
5. Replaces the masked region with the background frame


## Author
Prince sah 
Check Portfolio  <a href="https://prince-sah-codes.github.io/portfolio/" target="_blank">
    <img src="https://skillicons.dev/icons?i=github" height="20"  />

## License
Open Source
