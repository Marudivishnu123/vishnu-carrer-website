from flask import Flask, render_template

app = Flask(__name__)
print(app)
# app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0


# @app.route('/')
# def index():
#     return render_template('index.html')


# @app.after_request
# def add_header(response):
#     response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
#     response.headers['Pragma'] = 'no-cache'
#     response.headers['Expires'] = '0'
#     return response


# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=5000, debug=True)


