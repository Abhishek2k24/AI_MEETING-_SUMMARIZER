let mediaRecorder;
let audioChunks = [];

// START RECORDING
async function startRecording() {
    try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });

        mediaRecorder = new MediaRecorder(stream);
        mediaRecorder.start();

        audioChunks = [];

        document.getElementById("status").innerText = "Recording...";

        mediaRecorder.ondataavailable = event => {
            audioChunks.push(event.data);
        };

    } catch (error) {
        alert("Microphone access denied!");
    }
}


// STOP RECORDING
function stopRecording() {

    if (!mediaRecorder) {
        alert("Recording not started!");
        return;
    }

    mediaRecorder.stop();

    document.getElementById("status").innerText = "Processing...";

    mediaRecorder.onstop = async () => {

        const audioBlob = new Blob(audioChunks, { type: "audio/wav" });

        const formData = new FormData();
        formData.append("audio", audioBlob);

        try {
            const response = await fetch("/upload", {
                method: "POST",
                body: formData
            });

            const result = await response.json();

            document.getElementById("transcript").innerText = result.text;
            document.getElementById("status").innerText = "Transcript Ready";

        } catch (error) {
            alert("Error processing audio.");
        }
    };
}


// GENERATE SUMMARY
async function generateSummary(meetingId) {

    try {
        const response = await fetch(`/generate_summary/${meetingId}`);
        const result = await response.json();

        document.getElementById("summary").innerText = result.summary;

    } catch (error) {
        alert("Error generating summary.");
    }
}