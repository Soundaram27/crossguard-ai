
# CROSSGUARD AI

### AI-Powered Smart Crossing Risk Detection and Early Warning System

**Tagline:** Detect Approaching Danger. Warn Before the Collision.

## 1. Project Overview

CROSSGUARD AI is a computer-vision-based road safety prototype designed to detect pedestrians and vehicles around a designated road-crossing zone.

It analyses video frames and provides preliminary CLEAR, CAUTION and HIGH RISK warning states based on detected objects within the zone.

## 2. Problem Statement

Pedestrians and vehicle riders may encounter dangerous situations at unsignalised crossings because of limited visibility and delayed awareness.

CROSSGUARD AI explores an additional AI-based warning mechanism to support safer crossing awareness.

## 3. Key Features

- Pedestrian detection
- Car and two-wheeler detection
- YOLO-based object detection
- Object tracking using ByteTrack
- Configurable crossing-zone monitoring
- Preliminary risk classification
- Visual warning display

## 4. Technologies Used

- Python
- Ultralytics YOLO
- OpenCV
- ByteTrack

## 5. Project Structure

CROSSGUARD-AI/
│
├── crossguard.py
├── requirements.txt
├── README.md
├── road_video.mp4
└── screenshots/

## 6. Installation

Install Python and the required packages.

```bash
pip install -r requirements.txt
```

## 7. Running the Project

1. Place your test video in the project folder.
2. Name it road_video.mp4.
3. Adjust the crossing-zone coordinates in crossguard.py.
4. Run:

```bash
python crossguard.py
```

## 8. Prototype Status

The project is under development.

Detection and warning performance must be tested using labelled video clips. The current rule-based warning logic is a preliminary demonstration, not a validated collision prediction system.

## 9. Future Enhancements

- Improved movement-aware risk assessment
- Audio and LED warning integration
- Real-time dashboard
- Testing in different lighting and weather conditions
- Controlled field pilot

## 10. Team

- R. Soundaram
- Thiravika N.
- Selvakaiya S.
- P. Harini

**Institution:** M. Kumarasamy College of Engineering  
**Department:** MCA

## 11. Road Safety Disclaimer

CROSSGUARD AI is an experimental prototype. It is not a certified traffic-control or collision-prevention device.
