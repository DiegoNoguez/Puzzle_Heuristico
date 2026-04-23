// URL de tu API Gateway (asegúrate de que esté definida)

async function resolverPuzzle() {
    const inputInicial = document.getElementById("inicial").value;
    const inputSolucion = document.getElementById("solucion").value;

    // Convertir inputs a arrays de números
    const estado_inicial = inputInicial.split(",").map(n => Number(n.trim()));
    const solucion = inputSolucion.split(",").map(n => Number(n.trim()));

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                estado_inicial,
                solucion
            })
        });

        const data = await response.json();

        console.log("RESPUESTA API:", data);

        // 🔥 Manejo robusto de respuesta Lambda/API Gateway
        let resultado;

        if (data.body) {
            // caso típico API Gateway
            try {
                resultado = JSON.parse(data.body);
            } catch (e) {
                console.error("Error parseando body:", e);
                resultado = [];
            }
        } else {
            // caso donde API ya devuelve JSON directo
            resultado = data.resultado || data;
        }

        const resultadoDiv = document.getElementById("resultado");
        resultadoDiv.innerHTML = "";

        if (!resultado || resultado.length === 0) {
            resultadoDiv.innerHTML = `<p class="text-red-500">Sin solución</p>`;
            return;
        }

        resultado.forEach((step, index) => {
            const el = document.createElement("div");
            el.className = "bg-gray-800 text-white p-2 rounded mb-2";
            el.innerText = `Paso ${index}: [${step}]`;
            resultadoDiv.appendChild(el);
        });

    } catch (error) {
        console.error("Error en fetch:", error);

        const resultadoDiv = document.getElementById("resultado");
        resultadoDiv.innerHTML = `<p class="text-red-500">Error conectando con la API</p>`;
    }
}