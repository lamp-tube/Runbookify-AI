let generatedRunbook = "";
async function uploadFile() {

    const fileInput =
        document.getElementById("fileInput");

    const file =
        fileInput.files[0];

    const formData =
        new FormData();

    formData.append("file", file);

    const response =
        await fetch(
            "http://127.0.0.1:8000/upload",
            {
                method: "POST",
                body: formData
            }
        );

    const data = await response.json();
	generatedRunbook = data.runbook;

    document.getElementById("output")
        .innerText = data.runbook;
}
function downloadRunbook() {

    const blob = new Blob(
    [generatedRunbook],
    { type: "text/markdown" }
);

const url =
    window.URL.createObjectURL(blob);

const a =
    document.createElement("a");

a.href = url;

a.download = "runbook.md";

a.click();

window.URL.revokeObjectURL(url);
}