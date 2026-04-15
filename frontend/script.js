async function checkSpam() {
    const message = document.getElementById("message").value;
    const resultEl = document.getElementById("result");
    const box = document.getElementById("resultBox");

    box.classList.remove("hidden");
    resultEl.innerText = "Checking...";

    const response = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: message })
    });

    const data = await response.json();

    if (data.prediction === "Spam") {
        resultEl.innerText = `⚠️ This message looks like spam\nConfidence: ${data.confidence}%`;
        box.style.background = "#fce8e6";
        resultEl.style.color = "#d93025";
    } else {
        resultEl.innerText = `✔️ This message looks safe\nConfidence: ${data.confidence}%`;
        box.style.background = "#e6f4ea";
        resultEl.style.color = "#188038";
    }
}