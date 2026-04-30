import tensorflow as tf
import tensorflow_hub as hub

# Load model only once
model = hub.load("https://tfhub.dev/google/movenet/multipose/lightning/1")
movenet = model.signatures['serving_default']

def detect(input_img):
    return movenet(input_img)



    