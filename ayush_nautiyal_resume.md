# Ayush Nautiyal

Gurugram, India · Open to Relocation\
<ayushnautiyaldevelopr@gmail.com> · +91 8532949512\
[GitHub](https://github.com/ayushnau) ·
[LinkedIn](https://www.linkedin.com/in/ayush-nautiyal-947266177/) ·
[LeetCode](https://leetcode.com/u/ayushnautiyal7060)

## Professional Summary

Engineer with about 4 years of experience who deploys voice AI agents
for enterprise clients and builds the data layer that shows whether they
work. Background in multi-tenant backends, payments and analytics
platforms, now focused on voice AI, ClickHouse and LLM agent systems.

## Technical Skills

-   **Languages:** TypeScript, JavaScript, Python, SQL, C++
-   **Voice AI & LLMs:** Voice AI Agents, Tool-Calling Agent Loops, LLM
    Extraction with Guardrails, Hybrid RAG (Vector + BM25, RRF,
    Reranking), Embeddings, Prompt Engineering, Streaming SSE, MCP
-   **LLM Stack:** OpenAI, Anthropic Claude, Google Gemini, Groq,
    Ollama, LangChain, Mastra, pgvector, ChromaDB
-   **Data & Analytics:** ClickHouse (Materialized Views), Metabase,
    PostgreSQL, MySQL, MongoDB, Redis, Typesense
-   **Backend & Frontend:** FastAPI, Node.js, Express, Hono, Bun,
    GraphQL, REST, React, Next.js, Remix, TailwindCSS, D3.js
-   **Cloud & Infra:** AWS (EC2, ECS, S3, Lambda), Docker, Kubernetes,
    Vercel, Supabase

## Professional Experience

### Integration Engineer (Forward Deployed) --- Bolna (YC F25)

**Gurugram, India · 05/2026 -- Present**\
[Bolna](https://www.bolna.ai) · Voice AI Platform

-   **Enterprise Voice Ordering (FDE):** Worked with the client's team
    to build and ship a **voice ordering agent**, and the order-capture
    service behind it, for a beverage company with about **4 million
    retail outlets**, replacing a customer service team. The agent takes
    spoken **Hinglish** orders and converts them into validated order
    line-items across nearly **40 brands**.
-   **Latency Reduction:** Cut the order resolver's response time from
    **3--5.5s to under 2s** on live calls by fixing a logging delay,
    then migrated it to the in-house **Python (FastAPI)** backend with
    direct LLM calls.
-   **Automated Voice Agent Testing:** Built an automated **bot-to-bot
    testing pipeline**, where a simulated caller runs real-time
    scenarios over calls and each transcript is scored by rule-based
    validators or an **LLM as judge**. This replaced manual test calls
    by **1k hours / year** and catches regressions before client
    go-live.
-   **ClickHouse Optimization:** Built ClickHouse **materialized views**
    that pre-compute call, billing and usage data for **Metabase**
    dashboards and a price estimation API, making them faster and saving
    about **\$50k per year** in costs.

### Software Development Engineer (SDE) --- Petpooja (Transerg LLP)

**Remote · 08/2024 -- 04/2026**\
[Petpooja](https://www.petpooja.com) · Multi-Tenant Online Ordering
Platform

-   **Platform & Performance:** Built a multi-tenant storefront platform
    serving many merchants from a **single codebase**, with per-tenant
    **React SSR** for SEO. Cut API response times by **70%** through
    caching and bottleneck analysis.
-   **Payments & Discounts:** Integrated **Stripe, Razorpay, Datacap and
    Cashfree** handling **₹1 Crore+ monthly transactions**. Built a
    **discount engine** for coupons, BOGO and promotional offers, and a
    **cron orchestration system** processing **10k+ tasks daily**.

### Junior Software Engineer --- Betalectic

**Hyderabad, Telangana · 01/2023 -- 07/2024**\
Client Projects: Chick-fil-A, Wiredup

-   **Chick-fil-A Enterprise Analytics:** Engineered **D3.js**
    visualizations rendering **1M+ data points** in real time for
    executive dashboards, and implemented role-based access with SSO,
    reducing login issues by **85%**.
-   **Wiredup International Payments:** Built a currency exchange system
    supporting **70+ currencies** with real-time rates, and integrated
    **Sentry** monitoring that reduced **MTTR by 60%**.
-   **Search & UI Platform:** Implemented **Typesense** vector search
    across large datasets and built a reusable component library that
    cut frontend development time by **40%**.

## Projects & Open Source

### [Helpdesk AI](https://github.com/ayushnau/helpdesk-ai) · [Live Demo](https://helpdesk-ai-web.onrender.com)

Multi-tenant AI support agent that searches tenant-scoped knowledge
bases, reasons over results and cites sources. Built as a Turborepo
monorepo with a **Hono API**, **Next.js 15** admin dashboard and a
widget embeddable with one script tag.

-   **Hybrid RAG:** **pgvector** semantic search combined with **BM25**
    full-text search, merged via Reciprocal Rank Fusion.
-   **Agent Loop & Multi-Tenancy:** **Tool-calling agent loop** across
    Gemini, Groq and Ollama, with per-tenant prompts, tool sets and
    **token budget tracking**.

### [Minihog](https://github.com/ayushnau/minihog) · [npm Package](https://www.npmjs.com/package/minihog-sdk)

Self-hosted event analytics platform with a published **npm SDK** that
batches and retries events, cutting client API calls by **90%**, on an
idempotent ingestion pipeline.

### AsyncAPI (Linux Foundation)

Three paid Open Source Contributions (**\$400 each**) to tooling used at
PayPal, Salesforce and Slack:

-   [Turborepo
    migration](https://github.com/asyncapi/parser-js/issues/963) of
    `parser-js`
-   [Automated
    releases](https://github.com/asyncapi/generator/issues/1044) with
    Changesets
-   [CLI scaffolding](https://github.com/asyncapi/cli/issues/683)

## Education

### Sri Dev Suman University

**Dehradun, Uttarakhand**\
Bachelor of Computer Applications · GPA: 7.8\
07/2020 -- 06/2023
