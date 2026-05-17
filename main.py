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
        <title>Steal a Brainrot - Trading Hub</title>
        <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
        <script>
            // Base de données temporaire des items pour le calculateur
            const itemsData = {
                "brainrot-overlord": { name: "Brainrot Overlord", value: 5000, demand: "🔥 Très Haute" },
                "neon-trickster": { name: "Neon Trickster", value: 2500, demand: "⚡ Haute" },
                "skibidi-sigma": { name: "Skibidi Sigma", value: 1200, demand: "👍 Stable" },
                "rizzler-king": { name: "Rizzler King", value: 600, demand: "📉 Basse" },
                "mewing-pro": { name: "Mewing Pro", value: 150, demand: "❌ Très Basse" }
            };

            let sideA = [];
            let sideB = [];

            function addItem(itemId, side) {
                const item = itemsData[itemId];
                if (!item) return;

                if (side === 'A') {
                    sideA.push({ id: itemId, ...item });
                } else {
                    sideB.push({ id: itemId, ...item });
                }
                updateCalculator();
            }

            function removeItem(index, side) {
                if (side === 'A') {
                    sideA.splice(index, 1);
                } else {
                    sideB.splice(index, 1);
                }
                updateCalculator();
            }

            function updateCalculator() {
                // Calcul des totaux
                const totalA = sideA.reduce((sum, item) => sum + item.value, 0);
                const totalB = sideB.reduce((sum, item) => sum + item.value, 0);

                document.getElementById('total-a').innerText = totalA + " pts";
                document.getElementById('total-b').innerText = totalB + " pts";

                // Rendu visuel Side A
                const containerA = document.getElementById('list-a');
                containerA.innerHTML = sideA.map((item, index) => `
                    <div class="flex justify-between items-center bg-slate-800 p-2 rounded-lg border border-purple-500/20 text-sm">
                        <span>${item.name} (${item.value})</span>
                        <button onclick="removeItem(${index}, 'A')" class="text-rose-500 hover:text-rose-400 font-bold px-1">✕</button>
                    </div>
                `).join('');

                // Rendu visuel Side B
                const containerB = document.getElementById('list-b');
                containerB.innerHTML = sideB.map((item, index) => `
                    <div class="flex justify-between items-center bg-slate-800 p-2 rounded-lg border border-pink-500/20 text-sm">
                        <span>${item.name} (${item.value})</span>
                        <button onclick="removeItem(${index}, 'B')" class="text-rose-500 hover:text-rose-400 font-bold px-1">✕</button>
                    </div>
                `).join('');

                // Verdict du Trade
                const verdictBox = document.getElementById('verdict');
                if (totalA === 0 && totalB === 0) {
                    verdictBox.innerText = "Ajoute des items pour tester le trade";
                    verdictBox.className = "text-center py-3 bg-slate-800 rounded-xl text-slate-400 font-bold";
                    return;
                }

                const diff = totalB - totalA;
                const ratio = totalA > 0 ? (diff / totalA) * 100 : 100;

                if (ratio >= 15) {
                    verdictBox.innerText = "🔥 BIG WIN (Tu gagnes grave au change)";
                    verdictBox.className = "text-center py-3 bg-emerald-500/20 text-emerald-400 rounded-xl font-bold border border-emerald-500/30 text-lg";
                } else if (ratio > -15 && ratio < 15) {
                    verdictBox.innerText = "🤝 FAIR TRADE (Équitable)";
                    verdictBox.className = "text-center py-3 bg-blue-500/20 text-blue-400 rounded-xl font-bold border border-blue-500/30 text-lg";
                } else {
                    verdictBox.innerText = "🚨 LOSE (Tu te fais arnaquer)";
                    verdictBox.className = "text-center py-3 bg-rose-500/20 text-rose-400 rounded-xl font-bold border border-rose-500/30 text-lg";
                }
            }
        </script>
    </head>
    <body class="bg-slate-950 text-white font-sans min-h-screen">

        <nav class="border-b border-slate-800 bg-slate-900/50 backdrop-blur px-6 py-4 flex justify-between items-center">
            <span class="text-xl font-black text-transparent bg-clip-text bg-gradient-to-r from-purple-400 to-pink-500">
                BRAINROT VALUES 🚀
            </span>
            <div class="flex gap-4 text-sm font-semibold text-slate-300">
                <a href="#" class="text-purple-400">Calculateur</a>
                <a href="#values" class="hover:text-white transition">Liste des Valeurs</a>
            </div>
        </nav>

        <main class="max-w-6xl mx-auto p-4 md:p-8 space-y-12">

            <section class="bg-slate-900 p-6 rounded-2xl border border-slate-800 shadow-xl space-y-6">
                <h2 class="text-2xl font-extrabold">Calculateur de Trade</h2>
                
                <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
                    <div class="space-y-4 bg-slate-950/50 p-4 rounded-xl border border-purple-500/10">
                        <div class="flex justify-between items-center border-b border-slate-800 pb-2">
                            <h3 class="font-bold text-purple-400">Tu donnes :</h3>
                            <span id="total-a" class="font-mono bg-purple-500/10 px-2 py-0.5 rounded text-purple-300">0 pts</span>
                        </div>
                        <div id="list-a" class="space-y-2 min-h-[100px] flex flex-col justify-center text-slate-500 text-center text-xs">
                            Aucun item ajouté
                        </div>
                        <select onchange="if(this.value) { addItem(this.value, 'A'); this.value=''; }" class="w-full bg-slate-800 border border-slate-700 rounded-lg p-2 text-sm focus:outline-none focus:border-purple-500">
                            <option value="">+ Ajouter un item...</option>
                            <option value="brainrot-overlord">Brainrot Overlord (5000)</option>
                            <option value="neon-trickster">Neon Trickster (2500)</option>
                            <option value="skibidi-sigma">Skibidi Sigma (1200)</option>
                            <option value="rizzler-king">Rizzler King (600)</option>
                            <option value="mewing-pro">Mewing Pro (150)</option>
                        </select>
                    </div>

                    <div class="space-y-4 bg-slate-950/50 p-4 rounded-xl border border-pink-500/10">
                        <div class="flex justify-between items-center border-b border-slate-800 pb-2">
                            <h3 class="font-bold text-pink-400">Tu reçois :</h3>
                            <span id="total-b" class="font-mono bg-pink-500/10 px-2 py-0.5 rounded text-pink-300">0 pts</span>
                        </div>
                        <div id="list-b" class="space-y-2 min-h-[100px] flex flex-col justify-center text-slate-500 text-center text-xs">
                            Aucun item ajouté
                        </div>
                        <select onchange="if(this.value) { addItem(this.value, 'B'); this.value=''; }" class="w-full bg-slate-800 border border-slate-700 rounded-lg p-2 text-sm focus:outline-none focus:border-pink-500">
                            <option value="">+ Ajouter un item...</option>
                            <option value="brainrot-overlord">Brainrot Overlord (5000)</option>
                            <option value="neon-trickster">Neon Trickster (2500)</option>
                            <option value="skibidi-sigma">Skibidi Sigma (1200)</option>
                            <option value="rizzler-king">Rizzler King (600)</option>
                            <option value="mewing-pro">Mewing Pro (150)</option>
                        </select>
                    </div>
                </div>

                <div id="verdict" class="text-center py-3 bg-slate-800 rounded-xl text-slate-400 font-bold">
                    Ajoute des items pour tester le trade
                </div>
            </section>

            <section id="values" class="space-y-6">
                <h2 class="text-2xl font-extrabold">Grille des Valeurs Actuelles</h2>
                <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                    
                    <div class="bg-slate-900 p-4 rounded-xl border border-slate-800 hover:border-purple-500/30 transition shadow-md flex justify-between items-center">
                        <div>
                            <h3 class="font-bold text-lg">Brainrot Overlord</h3>
                            <p class="text-xs text-slate-400">Demande : 🔥 Très Haute</p>
                        </div>
                        <div class="text-right">
                            <span class="text-purple-400 font-mono font-bold block">5,000 pts</span>
                            <span class="text-[10px] bg-emerald-500/10 text-emerald-400 px-1.5 py-0.5 rounded">▲ En hausse</span>
                        </div>
                    </div>

                    <div class="bg-slate-900 p-4 rounded-xl border border-slate-800 hover:border-purple-500/30 transition shadow-md flex justify-between items-center">
                        <div>
                            <h3 class="font-bold text-lg">Neon Trickster</h3>
                            <p class="text-xs text-slate-400">Demande : ⚡ Haute</p>
                        </div>
                        <div class="text-right">
                            <span class="text-purple-400 font-mono font-bold block">2,500 pts</span>
                            <span class="text-[10px] bg-slate-500/10 text-slate-400 px-1.5 py-0.5 rounded">● Stable</span>
                        </div>
                    </div>

                    <div class="bg-slate-900 p-4 rounded-xl border border-slate-800 hover:border-purple-500/30 transition shadow-md flex justify-between items-center">
                        <div>
                            <h3 class="font-bold text-lg">Skibidi Sigma</h3>
                            <p class="text-xs text-slate-400">Demande : 👍 Stable</p>
                        </div>
                        <div class="text-right">
                            <span class="text-purple-400 font-mono font-bold block">1,200 pts</span>
                            <span class="text-[10px] bg-slate-500/10 text-slate-400 px-1.5 py-0.5 rounded">● Stable</span>
                        </div>
                    </div>

                </div>
            </section>

        </main>
    </body>
    </html>
    """
