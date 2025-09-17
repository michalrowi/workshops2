from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route('/')
def index():
    user = request.args.get('user', 'Guest')
    # 👇 Użytkownik kontroluje FRAGMENT KODU SZABLONU (greeting), który wstrzykujemy do template'u:
    greeting = request.args.get('greeting', '{{ user }}')

    template = f"""
    <html>
      <body>
        <h2>Welcome, {greeting}!</h2>
        <p>Here is your secure dashboard.</p>
      </body>
    </html>
    """
    return render_template_string(template, user=user)

if __name__ == '__main__':
    # Flaga w pliku (brak endpointu)
    with open('/app/flag.txt', 'w') as f:
        f.write('FLAG{ADVANCED_SSTI_EXPLOIT}')
    app.run(host='0.0.0.0', port=5000)
