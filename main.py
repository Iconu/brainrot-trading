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
        <title>Steal a Brainrot - Trade Calculator</title>
        <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
        <script>
            // VRAIE BASE DE DONNÉES DES ITEMS (Style TradeKitsune)
            const itemsData = {
                "dragon-cannelloni": { name: "Dragon Cannelloni", value: 180, demand: "🔥 Élevée", rarity: "Secret", color: "text-amber-400" },
                "hydra-dragon": { name: "Hydra Dragon Cannelloni", value: 140, demand: "🔥 Élevée", rarity: "Secret", color: "text-amber-400" },
                "tirilikalika": { name: "Tirilikalika Tirilikalako", value: 650, demand: "⚡ Légendaire", rarity: "Divine", color: "text-purple-400" },
                "capitano-moby": { name: "Capitano Moby", value: 25, demand: "👍 Stable", rarity: "Mythic", color: "text-red-400" },
                "burguro-fryuro": { name: "Burguro and Fryuro", value: 18, demand: "👍 Stable", rarity: "Mythic", color: "text-red-400" },
                "garama-madundung": { name: "Garama and Madundung", value: 10, demand: "📉 Faible", rarity: "S-Tier", color: "text-emerald-400" },
                "ketchuru-musturu": { name: "Ketchuru and Musturu", value: 6, demand: "📉 Faible", rarity: "A-Tier", color: "text-blue-400" },
                "lavadorito": { name: "Lavadorito Spinito", value: 6, demand: "📉 Faible", rarity: "A-Tier", color: "text-blue-400" }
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
                const totalA = sideA.reduce((sum, item) => sum + item.value, 0);
                const totalB = sideB.reduce((sum, item) => sum + item.value, 0);

                document.getElementById('total-a').innerText = totalA + " Value";
                document.getElementById('total-b').innerText = totalB + " Value";

                // Affichage Offre de gauche (Toi)
                const containerA = document.getElementById('list-a');
                containerA.innerHTML = sideA.map((item, index) => `
                    <div class="flex justify-between items-center bg-slate-950 p-3 rounded-xl border border-slate-800 shadow-inner">
                        <div>
                            <span class="font-bold ${item.color}">${item.name}</span>
                            <p class="text-[10px] text-slate-500">${item.rarity} • Demande: ${item.demand}</p>
                        </div>
                        <div class="flex items-center gap-3">
                            <span class="font-mono text-sm text-purple-400 font-bold">${item.value} V</span>
                            <button onclick="removeItem(${index}, 'A')" class="text-rose-500 hover:text-rose-400 font-bold bg-rose-500/10 p-1.5 rounded-lg text-xs">✕</button>
                        </div>
                    </div>
                `).join('');
                if(sideA.length === 0) containerA.innerHTML = '<p class="text-slate-600 text-xs py-4">Ajoute des items à ton offre</p>';

                // Affichage Offre de droite (Lui)
                const containerB = document.getElementById('list-b');
                containerB.innerHTML = sideB.map((item, index) => `
                    <div class="flex justify-between items-center bg-slate-950 p-3 rounded-xl border border-slate-800 shadow-inner">
                        <div>
                            <span class="font-bold ${item.color}">${item.name}</span>
                            <p class="text-[10px] text-slate-500">${item.rarity} • Demande: ${item.demand}</p>
                        </div>
                        <div class="flex items-center gap-3">
                            <span class="font-mono text-sm text-pink-400 font-bold">${item.value} V</span>
                            <button onclick="removeItem(${index}, 'B')" class="text-rose-500 hover:text-rose-400 font-bold bg-rose-500/10 p-1.5 rounded-lg text-xs">✕</button>
                        </div>
                    </div>
                `).join('');
                if(sideB.length === 0) containerB.innerHTML = '<p class="text-slate-600 text-xs py-4">Ajoute les items de son offre</p>';

                // Verdict Logic
                const verdictBox = document.getElementById('verdict');
                if (totalA === 0 && totalB === 0) {
                    verdictBox.innerText = "En attente d'items...";
                    verdictBox.className = "text-center py-4 bg-slate-900 rounded-xl text-slate-500 font-bold text-sm border border-slate-800";
                    return;
                }

                const diff = totalB - totalA;
                if (totalA === 0) {
                    verdictBox.innerText = "👉 Offre gratuite !";
                    verdictBox.className = "text-center py-4 bg-emerald-500/10 text-emerald-400 rounded-xl font-bold border border-emerald-500/20 text-xl shadow-lg shadow-emerald-500/5";
                    return;
                }

                const lossPercentage = (diff / totalA) * 100;

                if (lossPercentage >= 10) {
                    verdictBox.innerText = `🔥 BIG WIN (+${Math.round(lossPercentage)}%)`;
                    verdictBox.className = "text-center py-4 bg-emerald-500/10 text-emerald-400 rounded-xl font-bold border border-emerald-500/20 text-xl shadow-lg shadow-emerald-500/5";
                } else if (lossPercentage <= -10) {
                    verdictBox.innerText = `🚨 LOSE (${Math.round(lossPercentage)}%)`;
                    verdictBox.className = "text-center py-4 bg-rose-500/10 text-rose-400 rounded-xl font-bold border border-rose-500/20 text-xl shadow-lg shadow-rose-500/5";
                } else {
                    verdictBox.innerText = `🤝 FAIR (Équitable • ${diff >= 0 ? '+' : ''}${diff} V)`;
                    verdictBox.className = "text-center py-4 bg-amber-500/10 text-amber-400 rounded-xl font-bold border border-amber-500/20 text-xl shadow-lg shadow-amber-500/5";
                }
            }
        </script>
    </head>
    <body class="bg-[#0b0f19] text-slate-100 font-sans min-h-screen">

        <nav class="border-b border-slate-900 bg-[#0f1626]/80 backdrop-blur-md px-6 py-4 flex justify-between items-center sticky top-0 z-50">
            <div class="flex items-center gap-2">
                <span class="text-xl font-black tracking-wider text-transparent bg-clip-text bg-gradient-to-r from-purple-400 via-pink-500 to-amber-400">
                    SAB TRADE HUB
                </span>
                <span class="text-[10px] bg-purple-500/20 text-purple-400 px-2 py-0.5 rounded-full font-bold uppercase tracking-widest">BETA</span>
            </div>
            <div class="flex gap-6 text-sm font-medium text-slate-400">
                <a href="#" class="text-white border-b-2 border-purple-500 pb-1">Calculateur</a>
                <a href="#values" class="hover:text-slate-200 transition">Value List</a>
            </div>
        </nav>

        <main class="max-w-5xl mx-auto p-4 md:p-8 space-y-8">

            <div id="verdict" class="text-center py-4 bg-slate-900 rounded-xl text-slate-500 font-bold text-sm border border-slate-800">
                En attente d'items...
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                
                <div class="bg-[#0f1626] p-5 rounded-2xl border border-slate-900 shadow-xl flex flex-col justify-between space-y-4">
                    <div>
                        <div class="flex justify-between items-center border-b border-slate-800/60 pb-3 mb-3">
                            <h3 class="font-bold text-sm tracking-wide text-purple-400 uppercase">Ton Offre</h3>
                            <span id="total-a" class="font-mono bg-purple-500/10 px-3 py-1 rounded-xl text-purple-400 font-bold text-sm">0 Value</span>
                        </div>
                        <div id="list-a" class="space-y-2 min-h-[160px] flex flex-col justify-center text-center">
                            <p class="text-slate-600 text-xs py-4">Ajoute des items à ton offre</p>
                        </div>
                    </div>
                    <select onchange="if(this.value) { addItem(this.value, 'A'); this.value=''; }" class="w-full bg-[#070a13] border border-slate-800 rounded-xl p-3 text-sm text-slate-300 focus:outline-none focus:border-purple-500 transition cursor-pointer">
                        <option value="">+ Ajouter un Brainrot...</option>
                        <option value="tirilikalika">Tirilikalika (650 V)</option>
                        <option value="dragon-cannelloni">Dragon Cannelloni (180 V)</option>
                        <option value="hydra-dragon">Hydra Dragon (140 V)</option>
                        <option value="capitano-moby">Capitano Moby (25 V)</option>
                        <option value="burguro-fryuro">Burguro & Fryuro (18 V)</option>
                        <option value="garama-madundung">Garama & Madundung (10 V)</option>
                        <option value="ketchuru-musturu">Ketchuru & Musturu (6 V)</option>
                        <option value="lavadorito">Lavadorito Spinito (6 V)</option>
                    </select>
                </div>

                <div class="bg-[#0f1626] p-5 rounded-2xl border border-slate-900 shadow-xl flex flex-col justify-between space-y-4">
                    <div>
                        <div class="flex justify-between items-center border-b border-slate-800/60 pb-3 mb-3">
                            <h3 class="font-bold text-sm tracking-wide text-pink-400 uppercase">Leur Offre</h3>
                            <span id="total-b" class="font-mono bg-pink-500/10 px-3 py-1 rounded-xl text-pink-400 font-bold text-sm">0 Value</span>
                        </div>
                        <div id="list-b" class="space-y-2 min-h-[160px] flex flex-col justify-center text-center">
                            <p class="text-slate-600 text-xs py-4">Ajoute les items de son offre</p>
                        </div>
                    </div>
                    <select onchange="if(this.value) { addItem(this.value, 'B'); this.value=''; }" class="w-full bg-[#070a13] border border-slate-800 rounded-xl p-3 text-sm text-slate-300 focus:outline-none focus:border-pink-500 transition cursor-pointer">
                        <option value="">+ Ajouter un Brainrot...</option>
                        <option value="tirilikalika">Tirilikalika (650 V)</option>
                        <option value="dragon-cannelloni">Dragon Cannelloni (180 V)</option>
                        <option value="hydra-dragon">Hydra Dragon (140 V)</option>
                        <option value="capitano-moby">Capitano Moby (25 V)</option>
                        <option value="burguro-fryuro">Burguro & Fryuro (18 V)</option>
                        <option value="garama-madundung">Garama & Madundung (10 V)</option>
                        <option value="ketchuru-musturu">Ketchuru & Musturu (6 V)</option>
                        <option value="lavadorito">Lavadorito Spinito (6 V)</option>
                    </select>
                </div>

            </div>

            <section id="values" class="pt-6 space-y-4">
                <h2 class="text-xl font-extrabold tracking-wide text-slate-200">Database & Tiers Directs</h2>
                <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-4">
                    <div class="bg-[#0f1626] p-4 rounded-xl border border-slate-900 flex justify-between items-center">
                        <div>
                            <span class="font-bold text-purple-400">Tirilikalika</span>
                            <p class="text-xs text-slate-500">Divine</p>
                        </div>
                        <span class="font-mono font-bold text-sm bg-slate-950 px-2 py-1 rounded border border-slate-800">650 V</span>
                    </div>
                    <div class="bg-[#0f1626] p-4 rounded-xl border border-slate-900 flex justify-between items-center">
                        <div>
                            <span class="font-bold text-amber-400">Dragon Cannelloni</span>
                            <p class="text-xs text-slate-500">Secret</p>
                        </div>
                        <span class="font-mono font-bold text-sm bg-slate-950 px-2 py-1 rounded border border-slate-800">180 V</span>
                    </div>
                    <div class="bg-[#0f1626] p-4 rounded-xl border border-slate-900 flex justify-between items-center">
                        <div>
                            <span class="font-bold text-red-400">Capitano Moby</span>
                            <p class="text-xs text-slate-500">Mythic</p>
                        </div>
                        <span class="font-mono font-bold text-sm bg-slate-950 px-2 py-1 rounded border border-slate-800">25 V</span>
                    </div>
                </div>
            </section>

        </main>
    </body>
    </html>
    """
