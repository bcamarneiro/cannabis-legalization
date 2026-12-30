local repo = ""
local map = {}
local revisores = {}
local procura = {}

local function urlencode(s)
  return (s:gsub("[^A-Za-z0-9%-%._~]", function(c)
    return string.format("%%%02X", string.byte(c))
  end))
end

local function escape(s)
  return (s:gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"))
end

local function read_meta(meta)
  repo = pandoc.utils.stringify(meta.repo or "")
  map = {}
  for id, file in pairs(meta.sectionmap or {}) do
    map[id] = pandoc.utils.stringify(file)
  end
  -- Revisores por capítulo (site/revisores.json): lista vazia = ninguém ainda.
  revisores = {}
  for id, nomes in pairs(meta.revisores or {}) do
    local lista = {}
    for _, nome in ipairs(nomes) do
      table.insert(lista, escape(pandoc.utils.stringify(nome)))
    end
    revisores[id] = lista
  end
  -- Perfil de quem se procura para rever cada capítulo, enquanto ninguém o reviu.
  procura = {}
  for id, perfil in pairs(meta.procura or {}) do
    procura[id] = escape(pandoc.utils.stringify(perfil))
  end
end

local function add_actions(h)
  if h.level > 3 or h.identifier == "" then
    return nil
  end
  local id = h.identifier
  local enc = urlencode(id)
  local function issue(template, label)
    return string.format(
      '<a href="https://github.com/%s/issues/new?template=%s&section=%s">%s</a>',
      repo, template, enc, label)
  end
  local links = {
    string.format('<a class="permalink" href="#%s">Ligação</a>', id),
    '<button type="button" class="share-section" aria-label="Partilhar esta secção">Partilhar</button>',
    '<span class="issue-label">Levantar questão:</span>',
    issue("corrigir-erro-ou-fonte.yml", "Corrigir erro"),
    issue("propor-alteracao.yml", "Propor alteração"),
    issue("contestar-argumento.yml", "Contestar"),
  }
  if map[id] then
    table.insert(links, string.format(
      '<a href="https://github.com/%s/edit/main/%s">Sugerir alteração</a>', repo, map[id]))
  end
  local block = pandoc.RawBlock("html", '<p class="section-actions" data-pagefind-ignore="all">' .. table.concat(links, "") .. "</p>")
  local out = { h, block }
  if h.level == 1 and revisores[id] then
    local quem = '<a href="contribuir.html#rever">ninguém ainda</a>'
    if #revisores[id] > 0 then
      quem = table.concat(revisores[id], "; ")
    elseif procura[id] and procura[id] ~= "" then
      quem = quem .. ". Procura-se: " .. procura[id] .. "."
    end
    table.insert(out, pandoc.RawBlock("html",
      '<p class="revisto" data-pagefind-ignore>Revisto por: ' .. quem .. "</p>"))
  end
  return out
end

return { { Meta = read_meta }, { Header = add_actions } }
