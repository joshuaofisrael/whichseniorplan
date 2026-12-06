(function () {
  var select = document.getElementById("state-picker");
  var button = document.getElementById("state-go");
  function go() {
    if (select && select.value) window.location.href = select.value;
  }
  if (button) button.addEventListener("click", go);
  if (select) select.addEventListener("change", go);
})();

(function () {
  function past(el) {
    var end = el.getAttribute("data-valid-through");
    if (!end) return;
    var parts = end.split("-");
    if (parts.length !== 3) return;
    var last = new Date(Number(parts[0]), Number(parts[1]) - 1, Number(parts[2]), 23, 59, 59);
    if (isNaN(last.getTime()) || new Date() <= last) return;
    el.classList.add("is-expired");
    var msg = el.getAttribute("data-expired-text");
    if (!msg || el.querySelector(".year-expired-note")) return;
    var note = document.createElement("p");
    note.className = "year-expired-note";
    note.textContent = msg;
    el.appendChild(note);
  }
  document.querySelectorAll(".year-status[data-valid-through], .year-expiry[data-valid-through]").forEach(past);
})();
