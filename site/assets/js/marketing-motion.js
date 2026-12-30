(function () {
  if (!document.body.classList.contains("page-marketing")) return;

  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduced) return;

  var SCALE_MIN = 0.86;
  var SCALE_MAX = 1.03;
  var frames = [];

  function smoothstep(t) {
    if (t <= 0) return 0;
    if (t >= 1) return 1;
    return t * t * (3 - 2 * t);
  }

  /** Scale peaks when the frame center aligns with the viewport center; falls off with scroll. */
  function scaleForFrame(frame) {
    var rect = frame.getBoundingClientRect();
    var vh = window.innerHeight;
    if (vh <= 0) return SCALE_MIN;

    if (rect.bottom <= 0 || rect.top >= vh) {
      return SCALE_MIN;
    }

    var centerY = rect.top + rect.height * 0.5;
    var viewportCenter = vh * 0.5;
    var falloff = Math.max(vh * 0.52, rect.height * 0.65);
    var dist = Math.abs(centerY - viewportCenter);
    var linear = Math.max(0, 1 - dist / falloff);
    var t = smoothstep(linear);

    return SCALE_MIN + t * (SCALE_MAX - SCALE_MIN);
  }

  function applyFrameScale(frame) {
    var scale = scaleForFrame(frame);
    frame.style.transform = "scale(" + scale.toFixed(4) + ")";
  }

  function updateAllFrames() {
    for (var i = 0; i < frames.length; i++) {
      applyFrameScale(frames[i]);
    }
  }

  var ticking = false;
  function scheduleUpdate() {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(function () {
      updateAllFrames();
      ticking = false;
    });
  }

  function init() {
    frames = Array.prototype.slice.call(document.querySelectorAll(".phone-frame"));
    if (!frames.length) return;

    frames.forEach(function (frame) {
      frame.classList.add("phone-frame--scroll");
      frame.classList.remove("phone-frame--in", "phone-frame--out");
    });

    updateAllFrames();
    window.addEventListener("scroll", scheduleUpdate, { passive: true });
    window.addEventListener("resize", scheduleUpdate, { passive: true });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();