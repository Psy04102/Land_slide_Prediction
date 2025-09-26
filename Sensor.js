const socket = io('http://localhost:5000');
document.getElementById('sensor-data').innerHTML = data;


socket.on('sensor_update', (data) => {
  moistureEl.textContent = data.moisture;
  vibrationEl.textContent = data.vibration;
  gpsLatEl.textContent = data.gps.lat.toFixed(5);
  gpsLonEl.textContent = data.gps.lon.toFixed(5);
  riskEl.textContent = data.landslide_risk;
});
