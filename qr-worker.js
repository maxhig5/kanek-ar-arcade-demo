/* Finds the QR code in one camera frame, off the main thread (used where the browser has no
   built-in BarcodeDetector, e.g. iPhone Safari). Returns its four corners in frame pixels. */
importScripts('vendor/jsQR.js');
onmessage = function (e) {
  var m = e.data, r = null;
  try {
    r = jsQR(new Uint8ClampedArray(m.buf), m.w, m.h, { inversionAttempts: 'dontInvert' });
  } catch (err) { r = null; }
  postMessage({
    id: m.id,
    scale: m.scale,
    pts: r ? [r.location.topLeftCorner, r.location.topRightCorner, r.location.bottomRightCorner, r.location.bottomLeftCorner] : null
  });
};
