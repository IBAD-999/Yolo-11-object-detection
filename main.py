from ultralytics import YOLO
model = YOLO("yolo11n.pt") # load a pretrained model (recommended for training)
results = model("trafficvideo.mp4" , save=True) # predict on an image
