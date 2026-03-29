async function getPrediction() {

    document.getElementById("result").innerHTML = "⏳ Processing...";

    const data = {
        N: parseFloat(document.getElementById("N").value),
        P: parseFloat(document.getElementById("P").value),
        K: parseFloat(document.getElementById("K").value),
        temperature: parseFloat(document.getElementById("temperature").value),
        humidity: parseFloat(document.getElementById("humidity").value),
        ph: parseFloat(document.getElementById("ph").value),
        rainfall: parseFloat(document.getElementById("rainfall").value),
        city: document.getElementById("city").value
    };

    const response = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    });

    const result = await response.json();

    document.getElementById("result").innerHTML = `
        <h3>🌱 Crop: ${result.crop}</h3>
        <p>🌦 Temperature: ${result.weather.temperature}°C</p>
        <p>💰 Market Price: ₹${result.market_price}</p>
        <p>🧠 Advice: ${result.advice}</p>
    `;
}