# Models and providers

The model is chosen in the agent tool; the handbook instructions stay in the tool's instruction files ([using the handbook with any AI tool](ai-tools.md)). What changes with the model is how well instructions are followed, how much context fits, and where your code and data go.

```mermaid
flowchart LR
    T["Agent tool<br/>reads AGENTS.md and settings"] --> API{"Model API"}
    API --> VEN["Vendor API"]
    API --> DS["DeepSeek API<br/>OpenAI- and Anthropic-compatible"]
    API --> OR["OpenRouter<br/>one API, many models"]
    API --> OP["On-premises server<br/>vLLM, Ollama, llama.cpp"]
    OR --> M1["Meta Muse models"]
    OR --> M2["Other models"]
    OR -. "BYOK: your own provider keys" .-> PK["Provider accounts"]
```

## Before choosing a model

- **Data:** check where prompts and code go, how long the provider keeps them, and whether that is approved for the project's code and data ([TEAM-05](../lifecycle/team-practices.md#team-05--use-ai-tools-responsibly)). Never send secrets or real personal data to a model that is not approved for them.
- **Context:** the compact rule index, the settings and one task card take about 6,000 tokens ([reading cost](../reading-cost.md)); a coding agent also needs room for code and tool output. Prefer models and servers with at least 64,000 tokens of context for agent work.
- **Tool use:** agent tools need reliable tool calling. Smaller models often follow the handbook less reliably; compensate with stricter `agents.checkpoints`, `autonomy: implement` and stronger gates.
- **Evaluate:** run the project's [evaluation](evaluations.md) before switching an agent to a new model.
- **Several models:** when people or agents can choose between models or effort levels, map each size of work to one in `agents.models` and record usage in `agents.accounting` ([model choice and usage accounting](../agents/models-and-usage.md)).

## DeepSeek

DeepSeek offers an OpenAI-compatible API and an Anthropic-compatible API at `https://api.deepseek.com/anthropic`. Tools that speak either protocol can use it; for example, Claude Code can be pointed at the Anthropic-compatible endpoint with environment variables described in DeepSeek's documentation, and the project's `CLAUDE.md` and `AGENTS.md` work unchanged. Check DeepSeek's documentation for current model names and for which features of each tool are supported.

Reference: [DeepSeek: using the Anthropic API](https://api-docs.deepseek.com/guides/anthropic_api).

## OpenRouter, Meta Muse models and BYOK

OpenRouter gives one OpenAI-compatible API in front of many providers and models. Tools that accept an OpenAI-compatible endpoint, or that support OpenRouter directly (for example OpenCode, Cline, Kilo Code, Aider and Continue), can use any model it lists by its model ID, including Meta's **Muse** models (such as Muse Spark and the open-weight Muse Glimmer and Muse Spark Open). Pick the model ID from the model's OpenRouter page, as names and versions change.

**Bring your own key (BYOK):** you can add your own keys for upstream providers to OpenRouter. Requests then use your provider account, its rate limits and its billing, and OpenRouter tries your keys before its shared capacity; a setting can stop fallback to shared capacity. BYOK changes which credential is used, not which data policies apply: keep OpenRouter's provider and data-retention filters set to what the project allows.

The handbook setup does not change: the tool reads `AGENTS.md` and `handbook.settings.json` whatever model OpenRouter routes to. Pin the model ID in the tool's project configuration, so everyone, and the evaluation, uses the same model.

References: [OpenRouter BYOK](https://openrouter.ai/docs/features/byok), [Meta models on OpenRouter](https://openrouter.ai/meta).

## On-premises and air-gapped models

Run open-weight models on your own servers with an OpenAI-compatible server, such as vLLM or SGLang for teams and Ollama or llama.cpp for a single workstation, with tool calling enabled and a large enough context window (Ollama's default is small; raise it). Point an agent tool that accepts a custom endpoint at the server.

When the network is closed:

1. Clone the handbook repository to an internal location, at the release tag you use.
2. In `AGENTS.md` and the user-level instructions, replace the handbook URLs with the local path of `docs/v0/`, for example `/opt/handbook/docs/v0/rule-index-compact.md`.
3. Install the [skills](skills.md) from the clone; their links point to the public site, so tell the agent to read the same paths in the local clone instead.
4. Set `"$schema"` in settings files to the local schema path, or remove it.

Update the clone when you update `handbookVersion`.
