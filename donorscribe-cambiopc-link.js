/* Rivela il collegamento «Ho cambiato o perso il computer» solo quando il server lo consente (modulo-config.js: deviceRelease:true). */
(function () {
  'use strict';
  var C = window.DS_MODULO || {};
  if (!C.enabled || !C.deviceRelease) return;
  var el = document.querySelectorAll('[data-cambiopc]');
  for (var i = 0; i < el.length; i++) el[i].hidden = false;
})();
