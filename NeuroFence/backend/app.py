"""Flask application for the NeuroFence model upload page."""

from pathlib import Path
from uuid import uuid4

from flask import Flask, jsonify, render_template, request
from werkzeug.exceptions import RequestEntityTooLarge
from werkzeug.utils import secure_filename

PROJECT_ROOT = Path(__file__).resolve().parent.parent
UPLOAD_FOLDER = PROJECT_ROOT / "uploads"
ALLOWED_EXTENSIONS = {".safetensors", ".pt", ".pth"}
MAX_UPLOAD_SIZE = 2 * 1024 * 1024 * 1024

app = Flask(
    __name__,
    template_folder=str(PROJECT_ROOT / "templates"),
    static_folder=str(PROJECT_ROOT / "static"),
)
app.config["MAX_CONTENT_LENGTH"] = MAX_UPLOAD_SIZE + 1024 * 1024
app.config["UPLOAD_FOLDER"] = str(UPLOAD_FOLDER)


@app.get("/")
def upload_page():
    return render_template("upload.html", max_upload_size=MAX_UPLOAD_SIZE)


@app.post("/upload")
def upload_model():
    uploaded_file = request.files.get("model")
    if uploaded_file is None or not uploaded_file.filename:
        return jsonify(error="Choose a model file to upload."), 400

    safe_filename = secure_filename(uploaded_file.filename)
    extension = Path(safe_filename).suffix.lower()
    if not safe_filename or extension not in ALLOWED_EXTENSIONS:
        return jsonify(
            error="Unsupported file type. Upload a .safetensors, .pt, or .pth file."
        ), 400

    uploaded_file.stream.seek(0, 2)
    file_size = uploaded_file.stream.tell()
    uploaded_file.stream.seek(0)
    if file_size == 0:
        return jsonify(error="The selected file is empty."), 400
    if file_size > MAX_UPLOAD_SIZE:
        return jsonify(error="The file exceeds the 2 GB upload limit."), 413

    upload_folder = Path(app.config["UPLOAD_FOLDER"])
    upload_folder.mkdir(parents=True, exist_ok=True)
    stored_filename = "{}_{}".format(uuid4().hex, safe_filename)
    uploaded_file.save(upload_folder / stored_filename)

    return jsonify(
        message="Upload complete. No security scan has been run.",
        filename=stored_filename,
        safe_filename=safe_filename,
        size_bytes=file_size,
        format=extension.lstrip("."),
    ), 201


@app.errorhandler(RequestEntityTooLarge)
def handle_upload_too_large(_error):
    return jsonify(error="The file exceeds the 2 GB upload limit."), 413


if __name__ == "__main__":
    app.run(debug=False)