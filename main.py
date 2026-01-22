from utils.video_utils import read_video, save_video
from tracking.tracker import Tracker

def main():
    print("Hello, Football Analysis!")
    #read video file
    video_frames = read_video('dataset/08fd33_4.mp4')

    #save video file
    save_video(video_frames, 'outputs/test_output.avi')

    #initialize tracker
    tracker = Tracker('models/best.pt')
    #get object tracks
    tracks = tracker.get_object_tracks(video_frames)


if __name__ == "__main__":
    main()
