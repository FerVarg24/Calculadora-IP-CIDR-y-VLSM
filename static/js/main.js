(function () {
  "use strict";

  const IP_REGEX =
    /^(?:(?:25[0-5]|2[0-4]\d|[01]?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|[01]?\d?\d)$/;

  function esIpValida(valor) {
    return IP_REGEX.test(valor.trim());
  }

  document.addEventListener("click", function (e) {
    if (e.target.classList.contains("btn-remove-row")) {
      const row = e.target.closest(".subred-row");
      const container = document.getElementById("subredes-container");
      if (row && container && container.children.length > 1) {
        row.remove();
      }
    }
  });

  const cidrForm = document.getElementById("cidr-form");
  if (cidrForm) {
    cidrForm.addEventListener("submit", function (e) {
      const ip = document.getElementById("ip");
      if (ip && !esIpValida(ip.value)) {
        e.preventDefault();
        alert("Introduce una dirección IPv4 válida (ej. 192.168.0.1).");
        ip.focus();
      }
    });
  }

  const vlsmForm = document.getElementById("vlsm-form");
  if (vlsmForm) {
    vlsmForm.addEventListener("submit", function (e) {
      const redBase = document.getElementById("red_base");
      const prefijo = document.getElementById("prefijo");
      if (redBase && !esIpValida(redBase.value)) {
        e.preventDefault();
        alert("Introduce una dirección de red IPv4 válida.");
        redBase.focus();
        return;
      }
      if (prefijo) {
        const p = parseInt(prefijo.value, 10);
        if (isNaN(p) || p < 1 || p > 32) {
          e.preventDefault();
          alert("El prefijo debe estar entre 1 y 32.");
          prefijo.focus();
        }
      }
    });
  }
})();
