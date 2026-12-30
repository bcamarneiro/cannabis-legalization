/* Ferramentas só de leitura para agentes no navegador (WebMCP, ainda em rascunho:
   https://github.com/webmachinelearning/webmcp). Sem suporte no navegador, não faz nada. */
(function () {
  var mc = document.modelContext || navigator.modelContext;
  if (!mc || typeof mc.registerTool !== "function") return;
  var base = new URL(".", document.currentScript.src).href;
  var MAX = 20000, pagefind;

  function answer(data) {
    return { content: [{ type: "text", text: typeof data === "string" ? data : JSON.stringify(data) }] };
  }
  function getText(path) {
    return fetch(base + path).then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status + ": " + path);
      return r.text();
    });
  }
  function plain(html) {
    return new DOMParser().parseFromString(html, "text/html").body.textContent.replace(/\s+/g, " ").trim();
  }
  function search(input) {
    var limit = Math.min(Math.max(parseInt(input.limit, 10) || 5, 1), 10);
    pagefind = pagefind || import(base + "pagefind/pagefind.js");
    return pagefind.then(function (pf) { return pf.search(String(input.query || "")); }).then(function (found) {
      return Promise.all(found.results.slice(0, limit).map(function (r) { return r.data(); }));
    }).then(function (pages) {
      return answer(pages.map(function (p) {
        var hit = (p.sub_results && p.sub_results[0]) || p;
        return { page: decodeURIComponent(p.url.split("/").pop()) || "index.html", title: p.meta.title,
                 section: hit.title || p.meta.title, url: new URL(hit.url, base).href, excerpt: plain(hit.excerpt) };
      }));
    });
  }
  function read(input) {
    var page = String(input.page || "").split("#")[0].split("/").pop().replace(/\.md$/, "");
    try { page = decodeURIComponent(page); } catch (e) {}
    if (!/\.html$/.test(page)) return Promise.reject(new Error("page: nome de uma página, como «cronograma.html»"));
    var start = Math.max(parseInt(input.start, 10) || 0, 0);
    return getText(encodeURIComponent(page) + ".md").then(function (text) {
      var end = start + MAX;
      return answer(text.slice(start, end) + (end < text.length
        ? "\n\n[Continua: chame read_chapter com start=" + end + " de " + text.length + "]" : ""));
    });
  }

  [{
    name: "list_chapters",
    description: "List every chapter of the Portuguese cannabis regulation proposal, with a description and a link.",
    inputSchema: { type: "object", properties: {} },
    execute: function () { return getText("llms.txt").then(answer); }
  }, {
    name: "search_proposal",
    description: "Search the proposal (in Portuguese) and get the matching sections, with excerpts and links to cite.",
    inputSchema: { type: "object", required: ["query"], properties: {
      query: { type: "string", description: "Words to look for, in Portuguese, e.g. «clubes sociais»" },
      limit: { type: "integer", minimum: 1, maximum: 10, description: "How many results to return (default 5)" } } },
    execute: search
  }, {
    name: "read_chapter",
    description: "Read one page of the proposal as Markdown, with its numbered sources.",
    inputSchema: { type: "object", required: ["page"], properties: {
      page: { type: "string", description: "Page name or URL from the other tools, e.g. «cronograma.html»" },
      start: { type: "integer", minimum: 0, description: "Character to start from, to continue a long page (default 0)" } } },
    execute: read
  }].forEach(function (tool) {
    tool.annotations = { readOnlyHint: true };
    try { Promise.resolve(mc.registerTool(tool)).catch(function () {}); } catch (e) {}
  });
})();
