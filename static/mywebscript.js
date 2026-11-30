async function RunSentimentAnalysis() {
    const input = document.getElementById("textToAnalyze");
    const result = document.getElementById("system_response");
    const query = new URLSearchParams({ textToAnalyze: input.value });

    try {
        const response = await fetch(`/emotionDetector?${query}`);
        result.textContent = await response.text();
    } catch {
        result.textContent = "Could not reach the application. Please try again.";
    }
}

document.getElementById("emotion-form").addEventListener("submit", (event) => {
    event.preventDefault();
    RunSentimentAnalysis();
});
