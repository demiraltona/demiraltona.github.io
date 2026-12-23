(function () {
  var r = document.documentElement, b = [17, 19, 21, 24, 27, 31], v = null;
  try { v = +localStorage.getItem("harf") || null; } catch (e) {}
  function u(x) { r.style.setProperty("--boy", x + "px"); }
  if (v) u(v);
  document.addEventListener("click", function (e) {
    var d = e.target.getAttribute && e.target.getAttribute("data-harf");
    if (!d) return;
    var s = v || parseFloat(getComputedStyle(r).fontSize), i = 0;
    b.forEach(function (x, n) { if (Math.abs(x - s) < Math.abs(b[i] - s)) i = n; });
    v = b[Math.max(0, Math.min(b.length - 1, i + (+d)))];
    u(v);
    try { localStorage.setItem("harf", v); } catch (e) {}
  });
})();
