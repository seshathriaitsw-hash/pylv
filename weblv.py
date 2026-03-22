from flask import Flask, request, jsonify, render_template_string
from datetime import datetime

app = Flask(__name__)

# In-memory storage
responses = []

# HTML (embedded)
html_page = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>For Anjali ❤️</title>

<style>
body {
    margin: 0;
    font-family: Arial, sans-serif;
    overflow: hidden;
    background: linear-gradient(45deg, #ff9a9e, #fad0c4);
}

.container {
    height: 100vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    color: white;
    text-align: center;
}

h1 {
    font-size: 3rem;
}

h2 {
    margin-top: 10px;
    font-size: 1.5rem;
}

.btn {
    margin: 10px;
    padding: 12px 25px;
    border: none;
    border-radius: 30px;
    font-size: 1rem;
    cursor: pointer;
    transition: 0.3s;
}

.btn1 { background: #ff4d6d; color: white; }
.btn2 { background: #ff758f; color: white; }

.btn:hover {
    transform: scale(1.1);
    box-shadow: 0 0 15px rgba(255,255,255,0.7);
}

/* Floating hearts */
.heart {
    position: absolute;
    width: 20px;
    height: 20px;
    background: red;
    transform: rotate(45deg);
    animation: float 6s infinite;
}

.heart::before, .heart::after {
    content: '';
    position: absolute;
    width: 20px;
    height: 20px;
    background: red;
    border-radius: 50%;
}

.heart::before { top: -10px; left: 0; }
.heart::after { left: -10px; top: 0; }

@keyframes float {
    0% { transform: translateY(100vh) rotate(45deg); opacity: 1; }
    100% { transform: translateY(-10vh) rotate(45deg); opacity: 0; }
}

@media (max-width: 600px) {
    h1 { font-size: 2rem; }
    h2 { font-size: 1.2rem; }
}
</style>
</head>

<body>

<div class="container">
    <h1>Dear Anjali ❤️</h1>
    <h2>How are you Darling?</h2>

    <button class="btn btn1" onclick="sendResponse('I\\'m fine')">I'm fine</button>
    <button class="btn btn2" onclick="sendResponse('Miss you')">Miss you</button>
</div>

<script>
function sendResponse(ans) {
    fetch('/response', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ response: ans })
    })
    .then(res => res.json())
    .then(data => {
        alert("Sent ❤️");
    });
}

// Generate hearts
for (let i = 0; i < 25; i++) {
    let h = document.createElement("div");
    h.className = "heart";
    h.style.left = Math.random() * 100 + "vw";
    h.style.animationDuration = (3 + Math.random() * 3) + "s";
    document.body.appendChild(h);
}
</script>

</body>
</html>
"""

# Route: homepage
@app.route("/")
def home():
    return render_template_string(html_page)

# API: save response
@app.route("/response", methods=["POST"])
def save_response():
    data = request.get_json()
    resp = data.get("response")

    responses.append({
        "response": resp,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    return jsonify({"status": "saved"})

# API: view responses
@app.route("/response", methods=["GET"])
def get_responses():
    return jsonify(responses)


if __name__ == "__main__":
    app.run(debug=True)