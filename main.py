from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    translated_text = ""
    input_text = ""
    source_lang = "auto"
    target_lang = "en"

    if request.method == 'POST':
        input_text = request.form['text']
        source_lang = request.form['source_lang']
        target_lang = request.form['target_lang']
        try:
            translated_text = GoogleTranslator(source=source_lang, target=target_lang).translate(input_text)
        except Exception as e:
            translated_text = f"Xato: {e}"

    return render_template('index.html',
                           input_text=input_text,
                           translated_text=translated_text,
                           source_lang=source_lang,
                           target_lang=target_lang)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
