// Izin Bluetooth Android 12+
document.addEventListener('deviceready',()=>{const b=window.bluetoothle;if(!b)return;
const q=['requestPermissionBtScan','requestPermissionBtConnect','requestPermissionBtAdvertise','requestPermission'];
const next=()=>{const f=q.shift();if(!f)return;if(b[f])b[f](next,next);else next()};next()});
