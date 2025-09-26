// Webcam live stream setup
const webcamVideo = document.getElementById('webcam');


if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {
  navigator.mediaDevices.getUserMedia({ video: true, audio: false })
    .then(stream => {
      webcamVideo.srcObject = stream;
    })
    .catch(err => {
      console.error("Webcam access error:", err);
      const card = webcamVideo.closest('.card');
      if(card) {
        const errorMsg = document.createElement('p');
        errorMsg.style.color = '#f00';
        errorMsg.textContent = 'Webcam access denied or not available.';
        card.appendChild(errorMsg);
      }
    });
} else {
  const card = webcamVideo.closest('.card');
  if(card) {
    const errorMsg = document.createElement('p');
    errorMsg.style.color = '#f00';
    errorMsg.textContent = 'Webcam not supported in this browser.';
    card.appendChild(errorMsg);
  }
}