"""
In the context of ABA therapy, the adapted equation could be used to 
model the relationship between performance (R) and the amount 
of experience or exposure to stimuli (E):

R = (R_max * [E]) / (K_b + [E])

Here, R is how well the learner does the skill (for example, percent 
correct), R_max is the highest performance the learner can reach, and K_b is 
the amount of practice needed to reach half of R_max.

The rate of learning is the slope of the curve, not R itself:

dR/dE = (R_max * K_b) / (K_b + [E])^2

It is highest at the start and shrinks with practice.
"""
from flask import Flask, render_template, request
import numpy as np
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        r_max = float(request.form['r_max'])
        k_b = float(request.form['k_b'])
        e_min = float(request.form['e_min'])
        e_max = float(request.form['e_max'])

        e_values = np.linspace(e_min, e_max, 100)
        r_values = (r_max * e_values) / (k_b + e_values)

        plt.plot(e_values, r_values)
        plt.xlabel('Experience (E)')
        plt.ylabel('Performance (R)')
        plt.title('Performance vs Experience')

        img = io.BytesIO()
        plt.savefig(img, format='png')
        img.seek(0)
        graph_url = base64.b64encode(img.getvalue()).decode()

        plt.clf()

        return render_template('index.html', graph_url=graph_url)

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
