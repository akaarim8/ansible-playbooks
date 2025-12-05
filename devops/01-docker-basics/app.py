# A simple Python web server
# This is the app we'll package into a Docker container

from flask import Flask

# Create the web application
app = Flask(__name__)

# When someone visits the main page ("/"), show this message
@app.route("/")
def hello():
    return """
    <html>
        <head>
            <title>Docker Basics</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    margin: 0;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                }
                .container {
                    text-align: center;
                    padding: 40px;
                    background: rgba(255,255,255,0.1);
                    border-radius: 20px;
                }
                h1 { font-size: 3em; margin-bottom: 10px; }
                p { font-size: 1.2em; }
                .emoji { font-size: 4em; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="emoji">🐳</div>
                <h1>Hello from Docker!</h1>
                <p>Congratulations! Your first container is running!</p>
                <p>You just learned the basics of containerization.</p>
            </div>
        </body>
    </html>
    """

# Health check endpoint - useful for monitoring
@app.route("/health")
def health():
    return {"status": "healthy", "message": "App is running!"}

# Start the server
if __name__ == "__main__":
    # host="0.0.0.0" means accept connections from anywhere
    # This is needed for Docker to work properly
    app.run(host="0.0.0.0", port=5000)
