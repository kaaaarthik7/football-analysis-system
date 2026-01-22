from ultralytics import YOLO
import supervision as sv

class Tracker:
    def __init__(self, model_path: str):
        self.model = YOLO(model_path)
        self.tracker = sv.ByteTrack()

    def detect(self, frames):
        batch_size = 20
        detections = []
        for i in range(0, len(frames), batch_size):
            detections_batch = self.model.predict(frames[i:i+batch_size], conf=0.2)
            detections += detections_batch
            break 
        return detections
    
    def get_object_tracks(self, frames):
        
        detections = self.detect(frames)

        for frame_num, detection in enumerate(detections):
            class_names = detection.names 
            class_names_inversed = {v: k for k, v in class_names.items()}
            print(class_names)

            #convert to sv.detections format
            detection_svision = sv.Detections.from_ultralytics(detection)

            #convert goalkeeper to player object class
            for object_idx, class_id in enumerate(detection_svision.class_id):
                if class_names[class_id] == 'goalkeeper':
                    detection_svision.class_id[object_idx] = class_names_inversed['player']

            print(detection_svision)

            break