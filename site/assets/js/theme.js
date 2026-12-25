(function () {
  var STORAGE_KEY = "locateus-theme";
  var media = window.matchMedia("(prefers-color-scheme: dark)");
  var CYCLE = ["light", "dark", "system"];
  var ICONS = { light: "☀", dark: "☾", system: "◐" };
  var LABELS = {
    light: "Theme: light mode. Click to switch.",
    dark: "Theme: dark mode. Click to switch.",
    system: "Theme: match system. Click to switch.",
  };

  function resolve(mode) {
    if (mode === "dark") return "dark";
    if (mode === "light") return "light";
    return media.matches ? "dark" : "light";
  }

  function syncThemedScreenshots(resolved) {
    var theme = resolved || document.documentElement.getAttribute("data-theme") || "light";
    document.querySelectorAll("img.theme-screenshot").forEach(function (img) {
      var src =
        theme === "dark" ? img.getAttribute("data-src-dark") : img.getAttribute("data-src-light");
      if (src && img.getAttribute("src") !== src) img.setAttribute("src", src);
    });
  }

  function apply(mode) {
    var resolved = resolve(mode);
    document.documentElement.setAttribute("data-theme", resolved);
    document.documentElement.setAttribute("data-theme-mode", mode);
    document.documentElement.style.colorScheme = resolved;
    syncThemedScreenshots(resolved);
  }

  function getMode() {
    var stored = localStorage.getItem(STORAGE_KEY);
    if (stored === "light" || stored === "dark" || stored === "system") return stored;
    return "system";
  }

  function setMode(mode) {
    localStorage.setItem(STORAGE_KEY, mode);
    apply(mode);
    syncControls(mode);
  }

  function cycleTheme() {
    var current = getMode();
    var idx = CYCLE.indexOf(current);
    var next = CYCLE[(idx + 1) % CYCLE.length];
    setMode(next);
  }

  function syncControls(mode) {
    var btn = document.querySelector("[data-theme-cycle]");
    if (!btn) return;
    btn.setAttribute("aria-label", LABELS[mode] || LABELS.system);
    btn.setAttribute("title", mode.charAt(0).toUpperCase() + mode.slice(1));
    var icon = btn.querySelector(".theme-cycle__icon");
    if (icon) icon.textContent = ICONS[mode] || ICONS.system;
  }

  window.LocateUsTheme = { getMode: getMode, setMode: setMode, apply: apply, cycleTheme: cycleTheme };

  document.addEventListener("DOMContentLoaded", function () {
    var mode = getMode();
    apply(mode);
    syncControls(mode);

    var cycleBtn = document.querySelector("[data-theme-cycle]");
    if (cycleBtn) {
      cycleBtn.addEventListener("click", cycleTheme);
    }

    media.addEventListener("change", function () {
      if (getMode() === "system") apply("system");
    });
  });
})();