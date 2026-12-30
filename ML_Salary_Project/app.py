from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load the model
with open('salary_model.pkl', 'rb') as file:
    model = pickle.load(file)

@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    if request.method == 'POST':
        try:
            years_exp = float(request.form['exp'])
            prediction = model.predict(np.array([[years_exp]]))[0]
            prediction = round(prediction, 2)
        except:
            prediction = "Invalid input"
    return render_template('index.html', prediction=prediction)



if __name__ == '__main__':
    app.run(debug=True)
