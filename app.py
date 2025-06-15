from flask import Flask, request, render_template, jsonify
import openai
from whisper_model import transcribe_audio
from image_processor import extract_text_from_image
from PIL import Image
import base64
from io import BytesIO

app = Flask(__name__)
openai.api_key = "API key"

@app.route('/')
def index():
    return render_template("frontpage.html")

@app.route('/process', methods=['POST'])
def process():
    image_data = request.form.get("image")
    audio_file = request.files.get("audio")

    if image_data:
        image_bytes = base64.b64decode(image_data.split(',')[1])
        image = Image.open(BytesIO(image_bytes))
        text_from_image = extract_text_from_image(image)
    else:
        text_from_image = "No image provided."

    if audio_file:
        spoken_text = transcribe_audio(audio_file)
    else:
        spoken_text = "No audio provided."
#     GPT prompt
    prompt = f"""
    A student drew: "{text_from_image}". 
    They asked (via audio): "{spoken_text}". 
    Please provide an educational explanation or solution.
    """
#      Call OpenAI API
    completion = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    answer = completion.choices[0].message.content

    return jsonify({'reply': answer})

if __name__ == "__main__":
    app.run(debug=True)
