# HTS Lookup MCP client examples

Minimal client configuration for the remote **HTS Lookup API** MCP server. It
gives an agent US tariff data: HTS search, exact rates, an itemised landed-cost
breakdown, trade actions, and OFAC screening.

- Server: `https://hts.epi.me/mcp` (Streamable HTTP, POST JSON-RPC)
- Docs: https://hts.epi.me/docs
- Discovery card: https://hts.epi.me/.well-known/agent-card.json
- Registry: `me.epi.hts/hts-lookup`
- Glama connector: [![HTS Lookup MCP connector](https://glama.ai/mcp/connectors/me.epi.hts/hts-lookup/badges/score.svg)](https://glama.ai/mcp/connectors/me.epi.hts/hts-lookup)

This repository contains **client configuration only**. The server source is not
published here.

## Tools

| Tool | Price | What it does |
|---|---|---|
| `search_hts` | free | Candidate 8-digit HTS lines for a product description |
| `get_hts_code` | paid | Exact MFN/special/other rates and units |
| `estimate_duty` | paid | Duty for a customs value |
| `estimate_landed_cost` | paid | Itemised breakdown: MFN, 301, 232, forced labour, AD/CVD coverage, MPF/HMF, with citations |
| `get_trade_actions` | paid | Section 301/232, forced labour, AD/CVD match, IEEPA status |
| `classify_product` | paid | Ranked candidates with duty flags |
| `screen_sanctions` | paid | OFAC SDN name-similarity candidates |
| `estimate_landed_cost_batch` | paid | Up to 200 rows in one call |

Paid MCP tools return an x402 payment requirement in the JSON-RPC error data.
Without a key, each MCP client gets 20 free paid-tool calls per day. An API key
(`X-API-Key` or `Authorization: Bearer`) removes the per-call payment.

## Quick check

```bash
curl -sS https://hts.epi.me/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"hts-client-example","version":"1.0"}}}'
```

## Configuration files

- `examples/claude_desktop_config.json`
- `examples/cursor_mcp.json`
- `examples/vscode_settings.json`
- `examples/curl.md` — initialize, list tools, call a tool
- `examples/python_stdio_bridge.py` — optional local stdio bridge for clients that
  only speak stdio

## Notes

- The server is informational: not a customs ruling, not legal advice.
- Prices are in USDC on Base or Solana for x402; a prepaid API key is available at
  https://hts.epi.me/pricing.
- Do not put API keys in this repository or in client-side code.

MIT licensed client examples.
