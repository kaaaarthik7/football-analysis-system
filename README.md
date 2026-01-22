# Football Analysis Project 🏈

A computer vision project for football player detection and analysis using YOLO models.

## Project Overview
This project uses deep learning to analyze football footage, detecting and tracking players, referees, and other objects on the field.

## Features
- Player detection using YOLOv8
- Real-time object tracking
- Performance analysis
- Video processing capabilities

## Setup Instructions

### Prerequisites
- Python 3.8+
- pip package manager

### Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/football-analysis.git
cd football-analysis
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

### Dataset Setup
1. Sign up for a Roboflow account at [app.roboflow.com](https://app.roboflow.com)
2. Get your API key from Account Settings → Roboflow Keys
3. Update the API key in the notebook files

## Usage

### Running the Base YOLO Model
```bash
python base_yolo.py
```

### Training Custom Models
Open and run the Jupyter notebooks in the `train/` directory:
- `yolo_v5.ipynb` - YOLOv5 training pipeline

## Project Structure
```
football_analysis/
├── base_yolo.py          # Base YOLO implementation
├── requirements.txt      # Python dependencies
├── global_packages.txt   # Global package list
├── train/               # Training scripts and notebooks
│   └── yolo_v5.ipynb   # YOLOv5 training notebook
├── dataset/            # Dataset files (not tracked)
├── runs/               # Training outputs (not tracked)
└── README.md           # This file
```

## Model Files
- Download YOLOv8 weights from [official repository](https://github.com/ultralytics/ultralytics)
- Place model files in the root directory

## Contributing
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Daily Progress
Check the commit history to see daily improvements and features added to the project.

## License
This project is open source and available under the [MIT License](LICENSE).

## Contact
Feel free to reach out for questions or collaboration opportunities!

---
*This project is part of my computer vision portfolio. Follow along for daily updates and improvements!*