import cv2
import tensorflow as tf
import numpy as np
from model.movenet_model import detect
from utils.pose_utils import loop_people

def process_image(input_path, output_path):
    frame = cv2.imread(input_path)

    img = tf.image.resize_with_pad(
        tf.expand_dims(frame, axis=0), 384, 640
    )
    input_img = tf.cast(img, dtype=tf.int32)

    results = detect(input_img)
    keypoints = results['output_0'].numpy()[:, :, :51].reshape((6,17,3))

    loop_people(frame, keypoints)

    cv2.imwrite(output_path, frame)

    return output_path

    