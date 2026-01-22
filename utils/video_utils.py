import cv2 as cv


def read_video(videopath):
    cap = cv.VideoCapture(videopath)
    if not cap.isOpened():
        print("Error: Could not open video.")
        return None
    
    frames = []
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(frame)
    return frames

def save_video(output_frames, output_path):
    video = cv.VideoWriter_fourcc(*'XVID')
    out = cv.VideoWriter(output_path, video, 24, (output_frames[0].shape[1], output_frames[0].shape[0]))
    for frame in output_frames:
        out.write(frame)

    out.release()