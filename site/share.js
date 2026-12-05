/* Partilha de passagens e de secções. Sem bibliotecas. Conta, sem cookies, que secções se lêem
   e que excertos se seleccionam ou partilham (PostHog, se estiver carregado). */
(function () {
  var content = document.getElementById("content");
  if (!content) return;
  var coarse = window.matchMedia && matchMedia("(pointer: coarse)").matches;
  var canShare = !!navigator.share && coarse; // no desktop copiar é melhor que o menu nativo
  var bar, toast, toastTimer, current = null, timer, dismissed = false, scrolling = false;

  function el(tag, attrs, text) {
    var n = document.createElement(tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (text) n.textContent = text;
    return n;
  }
  function pageUrl() { return location.origin + location.pathname + location.search; }
  function words(s) { return s.split(/\s+/).filter(Boolean); }
  function frag(s) { return encodeURIComponent(s).replace(/-/g, "%2D"); }

  function sectionId(node) {
    var hs = content.querySelectorAll("h1[id],h2[id],h3[id],h4[id]"), id = "";
    for (var i = 0; i < hs.length; i++) {
      if (hs[i].compareDocumentPosition(node) & Node.DOCUMENT_POSITION_FOLLOWING) id = hs[i].id; else break;
    }
    return id;
  }
  // Text Fragment só liga dentro de um bloco: usa o primeiro bloco da selecção.
  function passageUrl(text, node) {
    var first = text.split(/\n+/)[0].replace(/\s+/g, " ").trim(), w = words(first);
    var t = w.length > 12 ? frag(w.slice(0, 5).join(" ")) + "," + frag(w.slice(-5).join(" ")) : frag(first);
    var id = sectionId(node);
    return pageUrl() + "#" + (id ? encodeURIComponent(id) : "") + ":~:text=" + t;
  }
  function quote(text) {
    var t = text.replace(/\s+/g, " ").trim();
    if (t.length > 200) t = t.slice(0, 200).replace(/\s+\S*$/, "") + "…";
    return "“" + t + "”";
  }

  function track(ev, props) {
    try { if (window.posthog && posthog.capture) posthog.capture(ev, props); } catch (e) {}
  }
  function excerpt(text) {
    var t = text.replace(/\s+/g, " ").trim();
    return t.length > 300 ? t.slice(0, 300) + "…" : t;
  }
  var lastSel = "", selTimer;
  function trackShare(via) {
    if (current) track("excerto_partilhado", { seccao: current.seccao, excerto: excerpt(current.text), via: via });
  }

  function say(msg) {
    if (!toast) { toast = el("div", { "class": "share-toast", role: "status", "aria-live": "polite" }); document.body.appendChild(toast); }
    toast.textContent = msg; toast.classList.add("on");
    clearTimeout(toastTimer); toastTimer = setTimeout(function () { toast.classList.remove("on"); }, 2200);
  }
  function copy(url) {
    var done = function () { say("Ligação copiada"); };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(url).then(done, function () { window.prompt("Copie a ligação:", url); });
    else window.prompt("Copie a ligação:", url);
  }
  function nativeShare(data) {
    navigator.share(data).catch(function () {});
  }
  function shareSection(url, title) {
    if (canShare) nativeShare({ title: title, url: url }); else copy(url);
  }

  function build() {
    bar = el("div", { "class": "share-bar", role: "toolbar", "aria-label": "Partilhar a passagem seleccionada", hidden: "" });
    var copyBtn = el("button", { type: "button", "data-act": "copy", "aria-label": "Copiar ligação para esta passagem" }, "Copiar ligação");
    bar.appendChild(copyBtn);
    if (canShare) bar.appendChild(el("button", { type: "button", "data-act": "share", "aria-label": "Partilhar esta passagem" }, "Partilhar"));
    if (!coarse) {
      [["x", "X"], ["linkedin", "LinkedIn"], ["whatsapp", "WhatsApp"], ["bluesky", "Bluesky"], ["email", "Email"]].forEach(function (s) {
        bar.appendChild(el("a", { href: "#", "data-net": s[0], target: "_blank", rel: "noopener noreferrer", "aria-label": "Partilhar no " + s[1] }, s[1]));
      });
    }
    // não deixar o clique na barra desfazer a selecção
    bar.addEventListener("mousedown", function (e) { e.preventDefault(); });
    bar.addEventListener("click", function (e) {
      var b = e.target.closest("[data-act]");
      if (!b || !current) return;
      trackShare(b.dataset.act === "copy" ? "copiar" : "partilhar");
      if (b.dataset.act === "copy") copy(current.url);
      else nativeShare({ title: document.title, text: quote(current.text), url: current.url });
    });
    bar.addEventListener("click", function (e) {
      var a = e.target.closest("[data-net]");
      if (a) trackShare(a.dataset.net);
    });
    document.body.appendChild(bar);
  }

  function links(c) {
    var q = quote(c.text), u = encodeURIComponent(c.url), both = encodeURIComponent(q + " " + c.url);
    var map = {
      x: "https://twitter.com/intent/tweet?text=" + encodeURIComponent(q) + "&url=" + u,
      linkedin: "https://www.linkedin.com/sharing/share-offsite/?url=" + u,
      whatsapp: "https://wa.me/?text=" + both,
      bluesky: "https://bsky.app/intent/compose?text=" + both,
      email: "mailto:?subject=" + encodeURIComponent(document.title) + "&body=" + both
    };
    Array.prototype.forEach.call(bar.querySelectorAll("[data-net]"), function (a) {
      a.href = map[a.dataset.net];
      if (a.dataset.net === "email") a.removeAttribute("target");
    });
  }

  function hide() { if (bar) bar.hidden = true; current = null; }

  function update() {
    var sel = window.getSelection();
    if (!sel || sel.isCollapsed || !sel.rangeCount) { if (!bar || !bar.contains(document.activeElement)) hide(); return; }
    var range = sel.getRangeAt(0), text = sel.toString().trim();
    if (dismissed || text.length < 8 || !content.contains(range.commonAncestorContainer)) { hide(); return; }
    if (!bar) build();
    current = { text: text, url: passageUrl(text, range.startContainer), seccao: sectionId(range.startContainer) };
    clearTimeout(selTimer);
    selTimer = setTimeout(function () {
      if (current && current.text === text && text !== lastSel && words(text).length >= 3) {
        lastSel = text;
        track("excerto_seleccionado", { seccao: current.seccao, excerto: excerpt(text), palavras: words(text).length });
      }
    }, 1500);
    links(current);
    bar.hidden = false;
    // desktop: por cima; toque: por baixo, para não tapar a selecção nem o menu do sistema
    var r = range.getBoundingClientRect(), bw = bar.offsetWidth, bh = bar.offsetHeight;
    if (r.bottom < 0 || r.top > window.innerHeight) { bar.hidden = true; return; } // selecção fora do ecrã
    var min = document.querySelector(".site-header").offsetHeight + 8, max = window.innerHeight - bh - 12;
    var top = coarse ? r.bottom + 16 : r.top - bh - 10;
    if (top < min) top = r.bottom + 10; // sem espaço por cima
    top = Math.max(min, Math.min(top, max)); // selecção maior que o ecrã: fica à vista
    var left = Math.max(8, Math.min(r.left + r.width / 2 - bw / 2, document.documentElement.clientWidth - bw - 8));
    bar.style.top = Math.round(top + window.scrollY) + "px";
    bar.style.left = Math.round(left + window.scrollX) + "px";
  }

  document.addEventListener("selectionchange", function () {
    dismissed = false;
    clearTimeout(timer); timer = setTimeout(update, coarse ? 250 : 120);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && bar && !bar.hidden) { dismissed = true; hide(); }
  });
  window.addEventListener("scroll", function () {
    if (bar && !bar.hidden && !scrolling) { scrolling = true; requestAnimationFrame(function () { scrolling = false; update(); }); }
  }, { passive: true });
  window.addEventListener("resize", function () { if (bar && !bar.hidden) update(); });

  content.addEventListener("click", function (e) {
    var b = e.target.closest(".share-section");
    if (!b) return;
    var h = b.parentNode.previousElementSibling;
    track("seccao_partilhada", { seccao: h && h.id ? h.id : "" });
    shareSection(pageUrl() + (h && h.id ? "#" + encodeURIComponent(h.id) : ""), h ? h.textContent.trim() : document.title);
  });

  // Secção lida: o título está na metade de cima do ecrã ou já passou acima dela (um scroll rápido
  // salta a faixa). Uma vez por secção e por página.
  if ("IntersectionObserver" in window) {
    var vistas = {};
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var h = e.target;
        if (!e.isIntersecting || vistas[h.id]) return;
        vistas[h.id] = true;
        track("seccao_vista", { seccao: h.id, titulo: h.textContent.replace(/\s+/g, " ").trim().slice(0, 120) });
      });
    }, { rootMargin: "100000px 0px -50% 0px" });
    Array.prototype.forEach.call(content.querySelectorAll("h2[id],h3[id]"), function (h) { io.observe(h); });
  }
})();
