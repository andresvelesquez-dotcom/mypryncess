from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Te Amo 💖</title>
<style>
    body {
        margin: 0;
        background: black;
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100vh;
        overflow: hidden;
    }

    h1 {
        font-size: 80px;
        font-family: Arial, sans-serif;
        color: #ff4fd8;
        text-shadow:
            0 0 10px #ff4fd8,
            0 0 20px #ff4fd8,
            0 0 40px #ff4fd8;
        animation: latido 1.5s infinite;
    }

    @keyframes latido {
        0%   { transform: scale(1); }
        50%  { transform: scale(1.2); }
        100% { transform: scale(1); }
    }

    .corazon {
        position: absolute;
        color: hotpink;
        font-size: 20px;
        animation: flotar 5s linear infinite;
    }

    @keyframes flotar {
        0% {
            transform: translateY(100vh);
            opacity: 1;
        }
        100% {
            transform: translateY(-10vh);
            opacity: 0;
        }
    }
</style>
</head>
<body>

<h1>Te amo 💖</h1>

<script>
    setInterval(() => {
        const c = document.createElement("div");
        c.className = "corazon";
        c.innerHTML = "💗";
        c.style.left = Math.random() * 100 + "vw";
        c.style.animationDuration = (3 + Math.random() * 3) + "s";
        document.body.appendChild(c);

        setTimeout(() => c.remove(), 5000);
    }, 300);
</script>

</body>
</html>
""")

if __name__ == "__main__":
    app.run()
