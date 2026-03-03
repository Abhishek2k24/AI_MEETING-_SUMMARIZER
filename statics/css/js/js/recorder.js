let mediaRecorder;
let audioChunks = [];

async function startRecording() {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    mediaRecorder = new MediaRecorder(stream);
    mediaRecorder.start();

    mediaRecorder.ondataavailable = event => {
        audioChunks.push(event.data);
    };
}

function stopRecording() {
    mediaRecorder.stop();

    mediaRecorder.onstop = async () => {
        const blob = new Blob(audioChunks);
        const formData = new FormData();
        formData.append("audio", blob);

        const response = await fetch("/upload", {
            method: "POST",
            body: formData
        });

        const result = await response.json();
        document.getElementById("transcript").innerText = result.text;
    };
}