from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():

    if request.method == 'POST':

        # Formdan ma'lumotlarni olish
        name = request.form['name']
        phone = request.form['phone']
        email = request.form['email']
        date = request.form['date']

        # Natijani result15.html ga yuborish
        return render_template(
            'result15.html',
            name=name,
            phone=phone,
            email=email,
            date=date
        )

    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)
