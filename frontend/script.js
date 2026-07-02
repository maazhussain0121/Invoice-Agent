const fileInput = document.getElementById("fileInput");
const preview = document.getElementById("preview");
const uploadBtn = document.getElementById("uploadBtn");
const status = document.getElementById("status");

let selectedFile = null;

fileInput.addEventListener("change", (e) => {
    preview.innerHTML = "";
    status.textContent = "";

    selectedFile = e.target.files[0];

    if (!selectedFile) return;

    const fileType = selectedFile.type;

    if (fileType.startsWith("image/")) {
        const img = document.createElement("img");
        img.src = URL.createObjectURL(selectedFile);
        preview.appendChild(img);
    }

    else if (fileType === "application/pdf") {
        const iframe = document.createElement("iframe");
        iframe.src = URL.createObjectURL(selectedFile);
        preview.appendChild(iframe);
    }

    else {
        preview.innerHTML = "<p>Unsupported file type.</p>";
    }
});

uploadBtn.addEventListener("click", async () => {

    if (!selectedFile) {
        alert("Please select a file.");
        return;
    }

    const formData = new FormData();
    formData.append("file", selectedFile);

    try {
        const response = await fetch("http://localhost:8000/upload", {
            method: "POST",
            body: formData,
        });

        if (!response.ok) {
            const errorData = await response.json().catch(() => null);
            throw new Error(errorData?.detail || `Upload failed with status ${response.status}`);
        }

        const data = await response.json();

        console.log(data);
        status.textContent = JSON.stringify(data, null, 2);
    } catch (err) {
        console.error(err);
        status.textContent = `Upload Failed: ${err.message}`;
    }

});
