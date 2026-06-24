function runEmotionAnalysis() {
    const text = document.getElementById("textToAnalyze").value;
    const result = document.getElementById("system_response");

    result.textContent = "Analyzing...";

    fetch(`/emotionDetector?textToAnalyze=${encodeURIComponent(text)}`)
        .then((response) => response.text())
        .then((data) => {
            result.textContent = data;
        })
        .catch(() => {
            result.textContent = "Unable to analyze the text. Please try again.";
        });
}
