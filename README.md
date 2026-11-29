<h1 align="center">Mert Mercan</h1>

<p align="center">
  <b>Software &amp; AI Developer · RAG, LLM applications &amp; multi-agent systems</b><br>
  İstanbul, Türkiye
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white" alt="Go">
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js">
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white" alt="Ollama">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker">
</p>

I build LLM-powered products that people can actually trust: retrieval pipelines that cite their sources, agents with guardrails and a human in the loop, and local-first tools that keep private data on the user's own machine.

- 🔎 **RAG:** hybrid retrieval (vector + BM25), reranking, grounded answers with citations
- 🤖 **Agents:** multi-agent orchestration, structured outputs, guardrails, approval flows
- 🔒 **Local-first AI:** running open models with Ollama / vLLM so data never leaves the device
- 🇹🇷 Turkish (native) · 🇬🇧 English

## Featured projects

<table>
<tr>
<td width="50%" valign="top">

### [MailRag](https://github.com/mertmmercan/MailRag)
A fully **offline email assistant**. Sync your mailbox over IMAP (or import `.mbox`), organise it with Outlook-style folders and move/copy rules, then ask questions in plain language and get answers with clickable sources.

Hybrid search (SQLite FTS5 + `bge-m3` embeddings, RRF fusion) · local LLM via Ollama · no cloud, no API costs.

`Python` `FastAPI` `SQLite` `Ollama` `RAG`

</td>
<td width="50%" valign="top">

### [Yazılım Ofisi](https://github.com/mertmmercan/yapay-zeka-yazilim-ofisi)
An **AI software team in a 3D office** that runs on your computer. A general-manager agent plans the work and hands it to software, test and security departments; every plan, fix and GitHub release waits for **your approval**.

Multi-agent orchestration · team-lead meetings · built-in secret scanning before publishing.

`JavaScript` `Node.js` `Multi-agent` `Claude`

</td>
</tr>
<tr>
<td><a href="https://github.com/mertmmercan/MailRag"><img src="https://raw.githubusercontent.com/mertmmercan/MailRag/main/docs/ekran.png" alt="MailRag"></a></td>
<td><a href="https://github.com/mertmmercan/yapay-zeka-yazilim-ofisi"><img src="https://raw.githubusercontent.com/mertmmercan/yapay-zeka-yazilim-ofisi/main/docs/ekran-goruntuleri/ofis.png" alt="Yazılım Ofisi"></a></td>
</tr>
</table>

## Production work

<sub>Private codebases built for clients and employers.</sub>

- **Multi-agent decisioning platform for e-commerce:** autonomous agents for customer-behaviour analysis (RFM segmentation, LTV, churn, bundling, win-back). Every decision is checked by guardrails and an arbiter before it is written to a single decision log.
- **Multi-agent content pipeline:** ingestion → drafting → fact-checking & compliance → editing → SEO, orchestrated end to end.
- **Multi-user local RAG service:** parallel ingestion and querying, embedding retrieval with CrossEncoder reranking, answers grounded in database records.
- **Intelligent document processing:** schema-driven (Pydantic) extraction from heterogeneous documents with generative models, able to run offline.
- **Email intelligence:** tasks and assignments extracted from email with generative AI and NER, delivered as structured JSON.
- **AI-assisted OKR & performance platform:** REST API with a local-or-hosted LLM module for performance prediction, risk analysis and KPI suggestions.

## Tech stack

| | |
|:--|:--|
| **Languages** | Python · TypeScript / JavaScript · Go · SQL |
| **LLMs & agents** | OpenAI & Claude APIs · Claude Agent SDK · MCP · LangChain · tool calling · structured outputs · guardrails · human-in-the-loop |
| **RAG & NLP** | embeddings · vector search · BM25 / hybrid retrieval · CrossEncoder reranking · NER · Hugging Face · sentence-transformers · Ollama · vLLM |
| **Backend & data** | FastAPI · Ray · Temporal.io · PostgreSQL · MSSQL · SQLite · Prisma · event-driven architecture |
| **Frontend & desktop** | React · Next.js · Electron |
| **DevOps** | Docker · GitHub Actions · Linux |

## Experience

- **GGSOFT** · Software & AI Developer, *Paperwork*

---

<details>
<summary><b>🇹🇷 Türkçe özet</b></summary>
<br>

Merhaba, ben Mert. Yapay zekâ destekli yazılımlar geliştiriyorum: kaynak göstererek cevap veren **RAG** sistemleri, onay akışlı **çok ajanlı** mimariler ve verinin kullanıcının bilgisayarından hiç çıkmadığı **yerel (offline) yapay zekâ** araçları.

- **[MailRag](https://github.com/mertmmercan/MailRag):** İnternetsiz çalışan e-posta asistanı. Maillerine soru sor, Outlook gibi klasör ve kurallarla düzenle.
- **[Yazılım Ofisi](https://github.com/mertmmercan/yapay-zeka-yazilim-ofisi):** Kendi bilgisayarında çalışan, 3D ofis görünümlü yapay zekâ yazılım ekibi.

Şu an **GGSOFT**'ta *Paperwork* üzerinde Yazılım ve Yapay Zekâ Geliştiricisi olarak çalışıyorum.

</details>
