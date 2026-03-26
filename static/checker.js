(function () {
  const form = document.getElementById("scan-form");
  const overlay = document.getElementById("scanning-overlay");
  const root = document.documentElement;

  const STORAGE_NEW_PREDICTION = "checker_new_prediction";

  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const SCAN_MS = reduceMotion ? 0 : 1000;

  function markNewPredictionNavigation() {
    try {
      sessionStorage.setItem(STORAGE_NEW_PREDICTION, "1");
    } catch (_) {}
  }

  function setParallax(e) {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const x = (e.clientX / window.innerWidth - 0.5) * 2;
    const y = (e.clientY / window.innerHeight - 0.5) * 2;
    root.style.setProperty("--checker-mx", x.toFixed(4));
    root.style.setProperty("--checker-my", y.toFixed(4));
  }

  document.addEventListener("mousemove", setParallax, { passive: true });

  /**
   * Scroll to spam/ham result only after a form submission we marked (not refresh / direct load).
   */
  function maybeScrollToNewPrediction() {
    let shouldScroll = false;
    try {
      shouldScroll = sessionStorage.getItem(STORAGE_NEW_PREDICTION) === "1";
    } catch (_) {}

    if (!shouldScroll) return;

    try {
      sessionStorage.removeItem(STORAGE_NEW_PREDICTION);
    } catch (_) {}

    const resultEl = document.querySelector(
      ".dash-result.dash-result--spam, .dash-result.dash-result--ham"
    );
    if (!resultEl) return;

    const fadeParts = resultEl.querySelectorAll(".result-text-fade");

    function revealResultText() {
      fadeParts.forEach(function (el) {
        el.classList.add("result-text-fade--visible");
      });
      requestAnimationFrame(function () {
        resultEl.classList.remove("dash-result--pending-text-reveal");
      });
    }

    if (reduceMotion) {
      revealResultText();
      resultEl.scrollIntoView({ behavior: "auto", block: "center" });
      return;
    }

    resultEl.classList.add("dash-result--pending-text-reveal");

    resultEl.scrollIntoView({ behavior: "smooth", block: "center" });

    let finished = false;
    function afterScrollSettles() {
      if (finished) return;
      finished = true;
      window.setTimeout(revealResultText, 0);
    }

    window.addEventListener("scrollend", afterScrollSettles, { once: true });
    window.setTimeout(afterScrollSettles, 1100);
  }

  maybeScrollToNewPrediction();

  if (!form || !overlay) return;

  form.addEventListener("submit", function (e) {
    const ta = form.querySelector('textarea[name="email_text"]');
    const text = ta && ta.value.trim();
    if (!text) return;

    if (reduceMotion || SCAN_MS === 0) {
      markNewPredictionNavigation();
      return;
    }

    e.preventDefault();
    overlay.hidden = false;
    form.classList.add("is-scanning");

    window.setTimeout(function () {
      markNewPredictionNavigation();
      HTMLFormElement.prototype.submit.call(form);
    }, SCAN_MS);
  });
})();
