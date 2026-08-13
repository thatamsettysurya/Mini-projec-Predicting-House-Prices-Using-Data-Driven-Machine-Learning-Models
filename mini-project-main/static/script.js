// ===============================
// Scroll Reveal Animation
// ===============================
const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add("visible");
        }
    });
}, { threshold: 0.2 });

document.querySelectorAll(".fade-in").forEach(el => observer.observe(el));


// ===============================
// Animated Counter
// ===============================
function animateValue(id, start, end, duration) {
    const obj = document.getElementById(id);
    if (!obj) return;

    let startTime = null;

    function step(timestamp) {
        if (!startTime) startTime = timestamp;
        const progress = timestamp - startTime;
        const percent = Math.min(progress / duration, 1);
        const value = Math.floor(percent * (end - start) + start);

        obj.innerHTML = "₹ " + value.toLocaleString();

        if (percent < 1) {
            requestAnimationFrame(step);
        }
    }

    requestAnimationFrame(step);
}


// ===============================
// On Page Load
// ===============================
window.addEventListener("load", function () {
    animateValue("avgPrice", 0, 180000, 2000);
    animateValue("maxPrice", 0, 750000, 2000);
    animateValue("minPrice", 0, 35000, 2000);
});


// ===============================
// Prediction Function
// ===============================
function predict() {

    const resultDiv = document.getElementById("result");

    // Loading Animation
    resultDiv.innerHTML = `
        <div class="mt-6 text-blue-400 font-semibold animate-pulse">
            Predicting Price...
        </div>
    `;

    const data = {
        "Neighborhood": "CollgCr",
        "Gr Liv Area": parseInt(document.getElementById("area").value) || 1500,
        "Lot Area": 5000,
        "Bedroom AbvGr": 3,
        "Full Bath": 2,
        "Overall Qual": 7,
        "Functional": "Typ",
        "Bsmt Qual": "Gd",
        "Garage Cars": 2,
        "Fireplaces": 1,
        "Total Bsmt SF": 800,
        "Year Built": parseInt(document.getElementById("year").value) || 2010
    };

    fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(result => {

        if (result.predicted_price) {
            resultDiv.innerHTML = `
                <div class="mt-6 text-3xl font-bold text-blue-400">
                    ₹ ${result.predicted_price.toLocaleString()}
                </div>
                <div class="text-gray-400 mt-2">
                    Estimated Market Value
                </div>
            `;
        } else {
            resultDiv.innerHTML = `
                <div class="mt-6 text-red-400">
                    ${result.error}
                </div>
            `;
        }

    })
    .catch(error => {
        resultDiv.innerHTML = `
            <div class="mt-6 text-red-400">
                Something went wrong.
            </div>
        `;
        console.error("Prediction Error:", error);
    });
}