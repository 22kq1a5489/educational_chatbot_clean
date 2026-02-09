// -----------------------------
// CHAT FUNCTION
// -----------------------------
function sendMessage() {
    let msg = document.getElementById("userInput").value;

    if (!msg) {
        alert("Please enter a question");
        return;
    }

    fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: msg })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("chatResponse").innerText = data.response;
    });
}

// -----------------------------
// VOICE INPUT
// -----------------------------
function startVoice() {
    if (!('webkitSpeechRecognition' in window)) {
        alert("Voice recognition not supported in this browser");
        return;
    }

    const recognition = new webkitSpeechRecognition();
    recognition.lang = "en-US";
    recognition.interimResults = false;

    recognition.onstart = function () {
        document.getElementById("chatResponse").innerText = "Listening...";
    };

    recognition.onresult = function (event) {
        const spokenText = event.results[0][0].transcript;
        document.getElementById("userInput").value = spokenText;
        sendMessage();
    };

    recognition.onerror = function () {
        document.getElementById("chatResponse").innerText =
            "Voice recognition error. Try again.";
    };

    recognition.start();
}

// -----------------------------
// PDF UPLOAD & DOWNLOAD
// -----------------------------
function uploadPDF() {
    let fileInput = document.getElementById("pdfFile");
    let file = fileInput.files[0];

    if (!file) {
        alert("Please select a PDF file");
        return;
    }

    let formData = new FormData();
    formData.append("pdf", file);

    document.getElementById("pdfStatus").innerText =
        "Uploading PDF and generating Q&A...";

    fetch("/upload_pdf", {
        method: "POST",
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("pdfStatus").innerText =
            data.message;

        // Show download button
        const downloadLink = document.getElementById("downloadLink");
        downloadLink.href = data.download_url;
        downloadLink.style.display = "inline";
    })
    .catch(error => {
        console.error(error);
        document.getElementById("pdfStatus").innerText =
            "Error generating PDF.";
    });
}
