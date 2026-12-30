// Conta as visitas de assistentes de IA e motores de busca que se identificam pelo nome.
// O Vercel só chama esta função nesses pedidos (site/vercel_output.py); quem lê o site não passa por aqui.
// O nome é o que o próprio pedido diz: não prova quem o fez.
const CHAVE = "__CHAVE__";
const HOST = "cannabisregulada.pt";
const PAGINAS = new Set(__PAGINAS__);
const AGENTES = {
  GPTBot: "training",
  ClaudeBot: "training",
  "OAI-SearchBot": "search",
  "Claude-SearchBot": "search",
  PerplexityBot: "search",
  Googlebot: "search",
  bingbot: "search",
  "ChatGPT-User": "user_request",
  "Claude-User": "user_request",
  "Perplexity-User": "user_request",
};

export function agente(ua) {
  return Object.keys(AGENTES).find((n) => new RegExp(`(?:^|[\\s;])${n}(?:/|[\\s;]|$)`, "i").test(ua || ""));
}

// Só nomes de ficheiros do site; o que não existir sai como «other», e a query nunca sai.
export function pagina(pathname) {
  let nome;
  try {
    nome = decodeURIComponent(pathname.slice(1)) || "index.html";
  } catch {
    return "other";
  }
  if (nome === "index.md") nome = "index.html.md";
  return PAGINAS.has(nome) ? `/${nome === "index.html" ? "" : nome}` : "other";
}

export default function conta(request, context, envia = fetch) {
  const url = new URL(request.url);
  const nome = agente(request.headers.get("user-agent"));
  if (nome && url.hostname === HOST) {
    context.waitUntil(
      envia("https://eu.i.posthog.com/capture/", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({
          api_key: CHAVE,
          event: "agent_visit",
          properties: {
            distinct_id: `agent:${nome === "bingbot" ? "Bingbot" : nome}`,
            agent: nome === "bingbot" ? "Bingbot" : nome,
            kind: AGENTES[nome],
            page_type: pagina(url.pathname),
            $host: HOST,
            $process_person_profile: false,
            $geoip_disable: true,
          },
        }),
        signal: AbortSignal.timeout(1000),
      }).catch(() => {}),
    );
  }
  return new Response(null, { headers: { "x-middleware-next": "1" } });
}
