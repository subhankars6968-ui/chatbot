from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

HTML = """
<h1>Chatbot is Live ✅</h1>
<form>
<input id="m" placeholder="hello my self Miazz">
<button>Send</button>
</form>
<p id="r"></p>
<script>
document.querySelector('form').onsubmit = async (e) => {
  e.preventDefault();
  let m = document.getElementById('m').value;
  let res = await fetch('/chat', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({msg:m})});
  let d = await res.json();
  document.getElementById('r').innerText = d.reply;
}
</script>
"""

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/chat', methods=['POST'])
def chat():
    msg = request.json.get('msg','').lower()
    if 'hi' in msg or 'hello' in msg:
        reply = "Hello How are you? 😊"
    elif 'kaise ho' in msg:
        reply = "I'm good,how about you !"
    else:
        reply = "Samajh gaya: " + msg
    return jsonify({'reply': reply})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
