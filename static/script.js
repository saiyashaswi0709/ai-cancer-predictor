console.log("JS LOADED");

document.getElementById("form").addEventListener("submit", async function(e) {
    e.preventDefault();

    console.log("FORM SUBMITTED");

    const tumor = document.getElementById("tumor").value;
    const age = document.getElementById("age").value;

    const resultDiv = document.getElementById("result");
    resultDiv.innerHTML = "Analyzing...";

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                tumor_size: parseFloat(tumor),
                age: parseInt(age)
            })
        });

        const data = await response.json();

        console.log("RESPONSE:", data);

        if (data.prediction >= 0.5) {
            resultDiv.innerHTML = "⚠️ High Risk";
            resultDiv.style.color = "red";
        } else {
            resultDiv.innerHTML = "✅ Low Risk";
            resultDiv.style.color = "green";
        }

    } catch (err) {
        console.error(err);
        resultDiv.innerHTML = "Error occurred!";
    }
});