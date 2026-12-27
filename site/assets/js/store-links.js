(function () {
  var config = window.LocateUsSiteConfig || {};
  var appUrl = (config.appStoreURL || "").trim();
  var playUrl = (config.playStoreURL || "").trim();
  var HEADER_OFFSET = 72;
  var VISIBILITY_RATIO = 0.35;

  function wireStoreLinks() {
    var appLink = document.querySelector('.store-link[data-store="app-store"]');
    var playLink = document.querySelector('.store-link[data-store="google-play"]');
    var rows = document.querySelectorAll("[data-store-row]");

    function enable(link, url) {
      if (!link || !url) return;
      link.href = url;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      link.classList.remove("store-link--disabled");
      link.removeAttribute("aria-disabled");
    }

    rows.forEach(function (row) {
      var app = row.querySelector('.store-link[data-store="app-store"]');
      var play = row.querySelector('.store-link[data-store="google-play"]');
      enable(app, appUrl);
      enable(play, playUrl);
    });

    document.querySelectorAll('.store-link[data-store="app-store"]').forEach(function (link) {
      if (!appUrl) {
        link.addEventListener("click", function (e) {
          e.preventDefault();
        });
      }
    });
    document.querySelectorAll('.store-link[data-store="google-play"]').forEach(function (link) {
      if (!playUrl) {
        link.addEventListener("click", function (e) {
          e.preventDefault();
        });
      }
    });
  }

  function rowVisibleEnough(row) {
    var rect = row.getBoundingClientRect();
    var viewportTop = HEADER_OFFSET;
    var viewportBottom = window.innerHeight;
    var visibleHeight =
      Math.min(rect.bottom, viewportBottom) - Math.max(rect.top, viewportTop);
    if (visibleHeight <= 0) return 0;
    return visibleHeight / rect.height;
  }

  function pickScrollTarget(rows) {
    if (!rows.length) return null;
    var list = Array.prototype.slice.call(rows);
    var notEnough = list.filter(function (row) {
      return rowVisibleEnough(row) < VISIBILITY_RATIO;
    });
    if (notEnough.length) return notEnough[0];
    if (list.length > 1) return list[list.length - 1];
    return list[0];
  }

  function scrollToStoreRow(row) {
    if (!row) return;
    row.scrollIntoView({ behavior: "smooth", block: "center" });
  }

  function handleDownloadNavClick(e) {
    var link = e.target.closest('a.nav-cta[href*="#download"]');
    if (!link) return;

    var href = link.getAttribute("href") || "";
    var onHome =
      document.body.classList.contains("page-marketing") ||
      /(^|\/)index\.html$/.test(window.location.pathname) ||
      window.location.pathname === "/" ||
      window.location.pathname.endsWith("/");

    var isSamePage =
      onHome &&
      (href === "#download" || href === "index.html#download" || href.endsWith("/index.html#download"));

    var fromOtherPage = !onHome && href.indexOf("#download") !== -1;

    if (!isSamePage && !fromOtherPage) return;

    if (fromOtherPage) {
      return;
    }

    e.preventDefault();
    var rows = document.querySelectorAll("[data-store-row]");
    scrollToStoreRow(pickScrollTarget(rows));
  }

  function handleHashOnLoad() {
    if (window.location.hash !== "#download") return;
    var rows = document.querySelectorAll("[data-store-row]");
    if (!rows.length) return;
    window.requestAnimationFrame(function () {
      scrollToStoreRow(pickScrollTarget(rows));
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    if (document.body.classList.contains("page-marketing")) {
      wireStoreLinks();
      handleHashOnLoad();
    }
    document.addEventListener("click", handleDownloadNavClick);
  });
})();