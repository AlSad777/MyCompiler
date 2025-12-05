function runCode() {
    let code = document.getElementById("code").value;

    fetch("http://127.0.0.1:5000/run", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ code: code })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("output").textContent = data.output;
    });
}