from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="fr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Steal a Brainrot - Value List</title>
        <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
    </head>
    <body class="bg-slate-950 text-white font-sans min-h-screen flex flex-col justify-center items-center">
        <div class="text-center p-8 bg-slate-900 rounded-2xl shadow-2xl border border-purple-500/30 max-w-md">
            <h1 class="text-3xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-purple-400 to-pink-500 mb-4">
                Brainrot Trading Values 🚀
            </h1>
            <p class="text-slate-400 mb-6">Le site est officiellement en ligne ! Prochaine étape : le calculateur de trade.</p>
            <div class="inline-block px-4 py-2 bg-purple-500/10 text-purple-400 border border-purple-500/20 rounded-full font-mono text-sm">
                Statut : En développement
            </div>
        </div>
    </body>
    </html>
    """