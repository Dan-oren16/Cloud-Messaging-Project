from flask import Flask, render_template, request, jsonify
from producer import publish_message

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("producer_ui.html")


@app.route("/publish", methods=["POST"])
def publish():
    data = request.get_json()
    content = data.get("message", "").strip()

    if not content:
        return jsonify({"error": "Message cannot be empty"}), 400

    try:
        publish_message(content)
        return jsonify({"status": "ok"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
