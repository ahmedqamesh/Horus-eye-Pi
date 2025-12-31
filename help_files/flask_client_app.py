from requests import request
from flask import Flask, jsonify
# Create an instance of the Flask class, passing in the name of the current module
app = Flask(__name__)   

# return a message to the server 
#client can only send GET requests
# Dynamic routes are used in web frameworks and APIs to create RESTful endpoints

# Define a route for the root URL ("/")
# This is is a static route that supports multiple HTTP methods.
@app.route('/', methods=['GET', 'POST'])

def health_check():
    if request.method == 'GET':
        return jsonify({"status": "OK"}), 200
    elif request.method == 'POST':
        return jsonify({"message": "POST received"}), 200

def hello_world():
    return jsonify(message='Hello, World I am in action!')

def index():
    # Function that handles requests to the root URL
    # Return a plain text response
    return "hello world"

if __name__ == "__main__":
    app.run(debug=True, port=5001)