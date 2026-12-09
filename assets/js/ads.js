/* Anime Watch-Order Wire — ad loader. Adsterra wired 5 Dec 2026 (site 6255176).
   page-top = 728x90 banner · page-bottom = 300x250 banner + Native banner
   (below content). Empty slots remove themselves — nothing shows.
   Per-placement invoke keys wired 9 Dec 2026 (Adsterra harvest): Native 32674956 · Smartlink 32674957 · 300x250 32674958 · 728x90 32674959. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'0d3f94ca0a1a8c740060414dd063be25','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/0d3f94ca0a1a8c740060414dd063be25/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'252fbe85c1e3916060b5746b939489b1','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/252fbe85c1e3916060b5746b939489b1/invoke.js\"></script><script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/16bdb8daeeef56620a3334e3f544f022/invoke.js\"></script><div id=\"container-16bdb8daeeef56620a3334e3f544f022\"></div>",
    "in-content": "<script>atOptions={'key':'252fbe85c1e3916060b5746b939489b1','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/252fbe85c1e3916060b5746b939489b1/invoke.js\"></script>"
  }
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
    var box = document.createElement("div");
    box.innerHTML = code;
    slot.appendChild(box);
    /* Adsterra codes are script tags — re-run them so they execute */
    box.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      if (!fill(slot)) {
        /* No code yet: remove the empty slot so no blank box ever shows */
        setTimeout(function () { slot.remove(); }, 4500);
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
