const canvas = document.getElementById('canvas');
const ctx = canvas.getContext('2d');
let painting = false;

canvas.addEventListener('mousedown', () => painting = true);
canvas.addEventListener('mouseup', () => {
  painting = false;
  ctx.beginPath();
});
canvas.addEventListener('mousemove', draw);

function draw(e) {
  if (!painting) return;
  ctx.lineWidth = 2;
  ctx.lineCap = 'round';
  ctx.strokeStyle = '#000';
  ctx.lineTo(e.offsetX, e.offsetY);
  ctx.stroke();
  ctx.beginPath();
  ctx.moveTo(e.offsetX, e.offsetY);
}

function clearCanvas() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
}

async function submitForm() {
  const image = canvas.toDataURL("image/png");
  const audioInput = document.getElementById('audioInput');
  const formData = new FormData();
  formData.append("image", image);
  if (audioInput.files.length > 0) {
    formData.append("audio", audioInput.files[0]);
  }

  const response = await fetch("/process", {
    method: "POST",
    body: formData
  });

  const result = await response.json();
  document.getElementById("result").innerText = result.reply;
}
