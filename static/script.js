document.addEventListener("DOMContentLoaded", function () {
    const filterSelect = document.getElementById("filter");
    const rows = Array.from(document.querySelectorAll("tbody tr"));
    let total = 0;
    const categoryTotals = {};

    rows.forEach(row => {
        const amount = parseFloat(row.children[1].innerText);
        const category = row.children[2].innerText;
        total += amount;

        if (!categoryTotals[category]) categoryTotals[category] = 0;
        categoryTotals[category] += amount;

        if (![...filterSelect.options].some(opt => opt.value === category)) {
            const option = document.createElement("option");
            option.value = category;
            option.text = category;
            filterSelect.appendChild(option);
        }
    });

    document.getElementById("totalAmount").innerText = total.toFixed(2);

    filterSelect.addEventListener("change", function () {
        const selected = this.value;
        rows.forEach(row => {
            const category = row.children[2].innerText;
            row.style.display = (selected === "All" || category === selected) ? "" : "none";
        });
    });
});
