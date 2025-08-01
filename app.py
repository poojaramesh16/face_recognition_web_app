from flask import Flask, request
import face_recognition, os

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def detect_face():
    if request.method == "POST":
        img = request.files["image"]
        filepath = "uploaded.jpg"
        img.save(filepath)
        image = face_recognition.load_image_file(filepath)
        faces = face_recognition.face_locations(image)
        if faces:
            return f"<h2>✅ {len(faces)} face(s) detected!</h2>"
        return "<h2>❌ No face detected.</h2>"
    return '''
    <h1>Face Detection App</h1>
    <form method="post" enctype="multipart/form-data">
      Select image: <input type="file" name="image" accept=".jpg,.png" />
      <input type="submit" value="Upload & Detect" />
    </form>
    '''

if __name__ == "__main__":
    app.run()