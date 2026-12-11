// Collapsible contents panel: highlights the current page, opens its sections,
// lists the page's sections, and remembers whether the reader closed the panel.
(function () {
  var root = document.documentElement;
  var nav = document.getElementById("hb-nav");
  var toggle = document.getElementById("hb-nav-toggle");
  if (!nav || !toggle) return;
  var narrow = window.matchMedia("(max-width: 1011px)");

  function normalize(path) {
    return path.replace(/(index|README)\.html$/, "");
  }

  function stored() {
    try { return localStorage.getItem("hb-nav"); } catch (e) { return null; }
  }

  function setOpen(open, remember) {
    root.classList.toggle("hb-nav-closed", !open);
    toggle.setAttribute("aria-expanded", String(open));
    if (remember && !narrow.matches) {
      try { localStorage.setItem("hb-nav", open ? "open" : "closed"); } catch (e) {}
    }
  }

  // Mark the current page; prefer a plain link over a section heading link.
  var here = normalize(window.location.pathname);
  var matches = Array.prototype.filter.call(nav.querySelectorAll("a[href]"), function (a) {
    return normalize(a.pathname) === here;
  });
  var current = matches.filter(function (a) { return !a.closest("summary"); })[0] || matches[0];

  if (current) {
    current.setAttribute("aria-current", "page");
    for (var d = current.closest("details"); d; d = d.parentElement.closest("details")) d.open = true;

    // List the page's own sections under its link.
    var headings = document.querySelectorAll(".markdown-body h2[id]");
    if (headings.length > 1) {
      var toc = document.createElement("ul");
      toc.className = "hb-toc";
      toc.setAttribute("aria-label", "On this page");
      headings.forEach(function (h) {
        var li = document.createElement("li");
        var a = document.createElement("a");
        a.href = "#" + h.id;
        a.textContent = h.textContent.trim();
        li.appendChild(a);
        toc.appendChild(li);
      });
      var summary = current.closest("summary");
      if (summary) summary.insertAdjacentElement("afterend", toc);
      else current.insertAdjacentElement("afterend", toc);
    }

    // Scroll the panel, not the page, to the current link.
    nav.scrollTop = Math.max(0, current.offsetTop - nav.clientHeight / 3);
  }

  setOpen(!root.classList.contains("hb-nav-closed"), false);

  toggle.addEventListener("click", function () {
    setOpen(root.classList.contains("hb-nav-closed"), true);
  });
  nav.addEventListener("click", function (e) {
    if (narrow.matches && e.target.closest("a")) setOpen(false, false);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && narrow.matches && !root.classList.contains("hb-nav-closed")) {
      setOpen(false, false);
      toggle.focus();
    }
  });
  narrow.addEventListener("change", function (e) {
    setOpen(!e.matches && stored() !== "closed", false);
  });
})();
