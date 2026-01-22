#yolo is used for detection, segmentation (COCO), pose (COCO), OBB (DOTAv1), and classification (ImageNET)
from ultralytics import YOLO

model = YOLO('models/best.pt')  #custom trained model 

results = model.predict(source="dataset/08fd33_4.mp4", save=True, project = "outputs", name = "football_analysis_1")
print(results[0]) #prints only the result of first frame 
for box in results[0].boxes:
    print(box) #prints the detected boxes of first frame

"""
 notes about the current output 
 - cls: the class id of the detected object. Eg: 0 for person, 32 for sports ball etc. 
        Note that the class ids depend on the dataset on which the model is trained on. We are using COCO dataset here.
 - conf: tells how certain the model is that the detected object is indeed the class it predicts.
         the value ranges from 0 to 1; with higher values indicating greater confidence.
 - is_track: False for now, as we are just doing prediction.
 - origin_shape: the original shape of the frame before any resizing or padding.
 - bounding box coordinates (xywh, xywhn, xyxy, xyxyn):
    - xywh: (x_center, y_center, width, height) - center coordinates with width and height in pixels.
    - xywhn: (x_center, y_center, width, height) - center coordinates with width and height normalized (0 to 1).
    - xyxy: (x_min, y_min, x_max, y_max) - top-left and bottom-right corner coordinates in pixels.
    - xyxyn: (x_min, y_min, x_max, y_max) - top-left and bottom-right corner coordinates normalized (0 to 1).


"""

