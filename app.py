from flask import Flask, render_template, request, jsonify
import os
import threading
import uuid

from utils.video_processor import process_video
from utils.image_processor import process_image

app = Flask(__name__)

# 📁 Folders
UPLOAD_FOLDER = "static/uploads"
OUTPUT_FOLDER = "static/outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# 🚫 GLOBAL LIMIT (max request size = 50MB)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50 MB

# 🧠 Tracking dictionaries
progress_dict = {}
output_files = {}

# 🏠 Home Page
@app.route("/")
def index():
    return render_template("index.html")


# 📸 IMAGE UPLOAD
@app.route("/upload_image", methods=["POST"])
def upload_image():
    file = request.files.get('image')

    if not file or file.filename == "":
        return "❌ No image selected"

    # ✅ IMAGE SIZE CHECK (5 MB)
    file.seek(0, os.SEEK_END)
    size = file.tell()
    file.seek(0)

    if size > 5 * 1024 * 1024:
        return "❌ Image exceeds 5MB limit"

    input_path = os.path.join(UPLOAD_FOLDER, file.filename)
    output_path = os.path.join(OUTPUT_FOLDER, "processed_" + file.filename)

    file.save(input_path)

    print("🖼️ Processing image...")
    process_image(input_path, output_path)
    print("✅ Image done!")

    return render_template(
        "result.html",
        type="image",
        image=output_path
    )


# 🎥 VIDEO UPLOAD (ASYNC + PROGRESS)
@app.route("/upload_video", methods=["POST"])
def upload_video():
    file = request.files.get('video')

    if not file or file.filename == "":
        return "❌ No video selected"

    # ✅ VIDEO SIZE CHECK (50 MB)
    file.seek(0, os.SEEK_END)
    size = file.tell()
    file.seek(0)

    if size > 50 * 1024 * 1024:
        return "❌ Video exceeds 50MB limit"

    input_path = os.path.join(UPLOAD_FOLDER, file.filename)

    job_id = str(uuid.uuid4())
    output_path = os.path.join(OUTPUT_FOLDER, f"{job_id}.mp4")

    file.save(input_path)

    progress_dict[job_id] = 0

    print(f"🎥 Started processing job: {job_id}")

    # 🔥 Run in background thread
    def run():
        process_video(input_path, output_path, progress_dict, job_id)
        output_files[job_id] = output_path
        print(f"✅ Completed job: {job_id}")

    threading.Thread(target=run).start()

    return render_template("processing.html", job_id=job_id)


# 📊 PROGRESS API
@app.route("/progress/<job_id>")
def progress(job_id):
    return jsonify({
        "progress": progress_dict.get(job_id, 0),
        "done": progress_dict.get(job_id, 0) == 100
    })


# 🎬 RESULT PAGE
@app.route("/result/<job_id>")
def result(job_id):
    video_path = output_files.get(job_id)

    if not video_path:
        return "❌ Processing not finished or invalid job ID"

    return render_template(
        "result.html",
        type="video",
        video=video_path
    )


# 🚫 ERROR HANDLER (File too large)
@app.errorhandler(413)
def too_large(e):
    return "❌ File too large! Max allowed size is 50MB", 413


# ▶️ Run App
if __name__ == "__main__":
    app.run(debug=True)