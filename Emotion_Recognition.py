<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Emotion Recognition from Speech</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-100 min-h-screen flex items-center justify-center">

  <div class="bg-white shadow-xl rounded-2xl p-8 w-full max-w-lg">
    <h1 class="text-2xl font-bold text-center mb-6 text-blue-600">🎙 Emotion Recognition from Speech</h1>

    <!-- Upload Section -->
    <div class="mb-4">
      <label class="block text-gray-700 font-medium mb-2">Upload Speech Audio (WAV/MP3):</label>
      <input type="file" id="audioFile" accept="audio/*" 
             class="w-full border border-gray-300 rounded-lg p-2">
    </div>

    <!-- Play Audio -->
    <div class="mb-4">
      <audio id="audioPlayer" controls class="w-full hidden"></audio>
    </div>

    <!-- Predict Button -->
    <div class="flex justify-center mb-4">
      <button onclick="predictEmotion()" 
              class="bg-blue-600 text-white px-5 py-2 rounded-lg hover:bg-blue-700 transition">
        🔍 Predict Emotion
      </button>
    </div>

    <!-- Result -->
    <div id="resultBox" class="hidden p-4 bg-gray-50 rounded-lg text-center">
      <p class="text-lg font-semibold text-gray-800">Predicted Emotion:</p>
      <p id="emotionResult" class="text-2xl font-bold text-green-600 mt-2"></p>
    </div>

  </div>

  <script>
    const audioFile = document.getElementById("audioFile");
    const audioPlayer = document.getElementById("audioPlayer");
    const resultBox = document.getElementById("resultBox");
    const emotionResult = document.getElementById("emotionResult");

    // Show audio player when file is uploaded
    audioFile.addEventListener("change", function() {
      const file = this.files[0];
      if (file) {
        const url = URL.createObjectURL(file);
        audioPlayer.src = url;
        audioPlayer.classList.remove("hidden");
      }
    });

    // Simulate prediction (later connect with backend ML model)
    function predictEmotion() {
      // For demo, pick random emotion
      const emotions = ["Happy 😀", "Sad 😢", "Angry 😡", "Neutral 😐", "Surprised 😮"];
      const randomEmotion = emotions[Math.floor(Math.random() * emotions.length)];
      
      resultBox.classList.remove("hidden");
      emotionResult.textContent = randomEmotion;

      // TODO: Replace this with backend API call
      // Example:
      // fetch("/predict", {
      //   method: "POST",
      //   body: FormData with audio file
      // }).then(res => res.json()).then(data => {
      //   emotionResult.textContent = data.emotion;
      // });
    }
  </script>

</body>
</html>