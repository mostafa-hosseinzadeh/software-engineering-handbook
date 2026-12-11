// Light and dark theme toggle. Follows the system setting until the reader chooses,
// then remembers the choice. Other scripts can listen for "hb-themechange" on document.
(function () {
  var root = document.documentElement;
  var button = document.getElementById("hb-theme-toggle");
  var system = window.matchMedia("(prefers-color-scheme: dark)");

  function stored() {
    try { return localStorage.getItem("hb-theme"); } catch (e) { return null; }
  }

  function apply(theme) {
    if (root.getAttribute("data-theme") !== theme) {
      root.setAttribute("data-theme", theme);
      document.dispatchEvent(new CustomEvent("hb-themechange", { detail: { theme: theme } }));
    }
    if (button) {
      button.setAttribute("aria-pressed", String(theme === "dark"));
      button.setAttribute("title", theme === "dark" ? "Switch to the light theme" : "Switch to the dark theme");
    }
  }

  apply(root.getAttribute("data-theme") || (system.matches ? "dark" : "light"));

  if (button) {
    button.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      try { localStorage.setItem("hb-theme", next); } catch (e) {}
      apply(next);
    });
  }
  system.addEventListener("change", function (e) {
    if (!stored()) apply(e.matches ? "dark" : "light");
  });
})();
