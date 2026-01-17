from flask import Flask, render_template
import requests

app = Flask(__name__)

def get_meme():
    url = "https://meme-api.com/gimme"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()  # catches HTTP errors

        data = response.json()  # safe JSON parsing

        meme_url = data.get("url")
        subreddit = data.get("subreddit")

        return meme_url, subreddit

    except Exception as e:
        print("Meme API error:", e)
        # fallback values
        return None, "API Error"

@app.route("/")
def home():
    meme_pic, subreddit = get_meme()
    return render_template(
        "index.html",
        meme_pic=meme_pic,
        subreddit=subreddit
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
