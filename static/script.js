// ==========================================================
// Top 10 Chart
// ==========================================================

if (typeof rows !== "undefined") {

    const top = [...rows]
        .sort((a, b) => b.score - a.score)
        .slice(0, 10);

    const ctx = document.getElementById("scoreChart");

    if (ctx) {

        new Chart(ctx, {

            type: "bar",

            data: {

                labels: top.map(r => r.file),

                datasets: [{

                    label: "Criticality Score",

                    data: top.map(r => r.score)

                }]

            },

            options: {

                responsive: true,

                indexAxis: "y",

                plugins: {

                    legend: {

                        display: false

                    }

                },

                scales: {

                    x: {

                        beginAtZero: true,
                        max: 100

                    }

                }

            }

        });

    }

}

// ==========================================================
// Search
// ==========================================================

const search = document.getElementById("search");

if (search) {

    search.addEventListener("keyup", function () {

        const value = this.value.toLowerCase();

        document.querySelectorAll("#scoreTable tbody tr")
            .forEach(row => {

                row.style.display =
                    row.innerText.toLowerCase().includes(value)
                        ? ""
                        : "none";

            });

    });

}

// ==========================================================
// Sort Table
// ==========================================================

document.querySelectorAll("#scoreTable th").forEach((header, index) => {

    header.style.cursor = "pointer";

    header.addEventListener("click", () => {

        const tbody = document.querySelector("#scoreTable tbody");

        const rows = [...tbody.querySelectorAll("tr")];

        const ascending = !header.classList.contains("asc");

        document
            .querySelectorAll("#scoreTable th")
            .forEach(h => h.classList.remove("asc", "desc"));

        header.classList.add(ascending ? "asc" : "desc");

        rows.sort((a, b) => {

            let x = a.children[index].innerText;
            let y = b.children[index].innerText;

            const nx = parseFloat(x);
            const ny = parseFloat(y);

            if (!isNaN(nx) && !isNaN(ny)) {

                return ascending
                    ? nx - ny
                    : ny - nx;

            }

            return ascending
                ? x.localeCompare(y)
                : y.localeCompare(x);

        });

        rows.forEach(r => tbody.appendChild(r));

    });

});

// ==========================================================
// Score Colors
// ==========================================================

document.querySelectorAll("#scoreTable tbody tr").forEach(row => {

    const cell = row.lastElementChild;

    const score = parseFloat(cell.innerText);

    if (score >= 80) {

        cell.classList.add("text-danger", "fw-bold");

    }
    else if (score >= 50) {

        cell.classList.add("text-warning", "fw-bold");

    }
    else {

        cell.classList.add("text-success", "fw-bold");

    }

});