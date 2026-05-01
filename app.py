from flask import Flask, render_template, request
import qrcode
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    qr_generated = False

    if request.method == 'POST':
        link = request.form.get('link')

        if link:
            img = qrcode.make(link)

            # Save QR code
            img_path = os.path.join('static', 'qr.png')
            img.save(img_path)

            qr_generated = True

    return render_template('index.html', qr_generated=qr_generated)

if __name__ == '__main__':
    app.run(debug=True)