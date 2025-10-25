from flask import Flask, render_template_string, request
import serial, time

# Ajuste conforme sua porta USB:
ser = serial.Serial('/dev/ttyACM0', 115200, timeout=1)
time.sleep(2)

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
  <title>Controle da Matriz RGB</title>
  <style>
    body { font-family: sans-serif; text-align: center; background: #111; color: white; }
    button { margin: 10px; padding: 15px 25px; font-size: 20px; border-radius: 10px; border: none; cursor: pointer; }
    .happy { background: gold; }
    .blink { background: orange; }
    .sad { background: dodgerblue; }
    .clear { background: gray; }
  </style>
</head>
<body>
  <h1>😎 Controle da Matriz RGB</h1>
  <button class="happy" onclick="send('happy')">😀 Feliz</button>
  <button class="blink" onclick="send('blink')">😉 Piscando</button>
  <button class="sad" onclick="send('sad')">😢 Triste</button>
  <button class="clear" onclick="send('clear')">Apagar</button>
  <script>
    function send(cmd) {
      fetch('/cmd?name=' + cmd);
    }
  </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/cmd')
def cmd():
    name = request.args.get('name', '')
    ser.write((name + '\n').encode())
    return ('', 204)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
