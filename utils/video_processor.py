import cv2
import tensorflow as tf
import numpy as np
from model.movenet_model import detect
from utils.pose_utils import loop_people


def process_video(input_path, output_path, progress_dict, job_id):
    cap = cv2.VideoCapture(input_path)

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = int(cap.get(cv2.CAP_PROP_FPS))

    if fps == 0:
        fps = 20

    out = cv2.VideoWriter(
        output_path,
        cv2.VideoWriter_fourcc(*'mp4v'),
        fps,
        (width, height)
    )

    frame_count = 0

    print("🚀 Processing started...")

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1

        # ✅ Update progress
        progress = int((frame_count / total_frames) * 100)
        progress_dict[job_id] = progress

        # Skip frames for speed
        if frame_count % 3 != 0:
            out.write(frame)
            continue

        frame_resized = cv2.resize(frame, (640, 480))

        img = tf.image.resize_with_pad(
            tf.expand_dims(frame_resized, axis=0), 384, 640
        )
        input_img = tf.cast(img, dtype=tf.int32)

        results = detect(input_img)
        keypoints = results['output_0'].numpy()[:, :, :51].reshape((6, 17, 3))

        loop_people(frame, keypoints)

        out.write(frame)

    cap.release()
    out.release()

    progress_dict[job_id] = 100

    print("✅ Processing completed!")

    return output_path