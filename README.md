<img src="assets/header.svg" width="100%" alt="Mert Mercan — Software &amp; AI Developer">

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=20&duration=3000&pause=900&color=79C0FF&background=10275A&center=true&vCenter=true&width=640&lines=%24+building+RAG+pipelines+that+cite+their+sources;%24+orchestrating+multi-agent+systems;%24+running+local+LLMs+%E2%80%94+your+data+stays+yours;%24+shipping+AI+people+can+trust" alt="Typing SVG">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/location-İstanbul,_TR-10275a?style=for-the-badge&logo=googlemaps&logoColor=58a6ff&labelColor=0a1633" alt="İstanbul">
  <img src="https://img.shields.io/badge/now-GGSOFT_·_Paperwork-10275a?style=for-the-badge&logo=githubactions&logoColor=58a6ff&labelColor=0a1633" alt="GGSOFT">
  <a href="https://www.linkedin.com/in/mertmmercann"><img src="https://img.shields.io/badge/LinkedIn-mertmmercann-10275a?style=for-the-badge&logo=linkedin&logoColor=58a6ff&labelColor=0a1633" alt="LinkedIn"></a>
</p>

---

### `~/about-me`

```python
class MertMercan:
    role      = "Software & AI Developer"
    company   = "GGSOFT · Paperwork"
    location  = "İstanbul, Türkiye"
    languages = ["Türkçe", "English"]
    linkedin  = "linkedin.com/in/mertmmercann"

    focus = {
        "rag":         "hybrid retrieval, reranking, grounded answers with citations",
        "agents":      "multi-agent orchestration, guardrails, human-in-the-loop",
        "local_first": "open models via Ollama / vLLM — data never leaves the device",
    }

    def motto(self) -> str:
        return "Ship AI people can trust."
```

### `~/featured-projects`

<table>
<tr>
<td width="50%" valign="top">

#### 📬 [MailRag](https://github.com/mertmmercan/MailRag)
A fully **offline email assistant**. Sync over IMAP (or import `.mbox`), organise with Outlook-style folders and move/copy rules, then ask questions in plain language and get answers with clickable sources.

```diff
+ hybrid search: SQLite FTS5 + bge-m3 embeddings (RRF)
+ local LLM via Ollama — no cloud, no API costs
```

</td>
<td width="50%" valign="top">

#### 🏢 [Yazılım Ofisi](https://github.com/mertmmercan/yapay-zeka-yazilim-ofisi)
An **AI software team in a 3D office** on your own machine. A general-manager agent plans the work for software, test and security departments; every plan, fix and release waits for **your approval**.

```diff
+ multi-agent orchestration & team-lead meetings
+ secret scanning before every GitHub release
```

</td>
</tr>
<tr>
<td><a href="https://github.com/mertmmercan/MailRag"><img src="https://raw.githubusercontent.com/mertmmercan/MailRag/main/docs/ekran.png" alt="MailRag"></a></td>
<td><a href="https://github.com/mertmmercan/yapay-zeka-yazilim-ofisi"><img src="https://raw.githubusercontent.com/mertmmercan/yapay-zeka-yazilim-ofisi/main/docs/ekran-goruntuleri/ofis.png" alt="Yazılım Ofisi"></a></td>
</tr>
</table>

### `~/production-work`

<sub>Private codebases built for clients and employers.</sub>

```yaml
- name: Multi-agent decisioning platform (e-commerce)
  what: autonomous agents for RFM segmentation, LTV, churn, bundling & win-back
  how:  every decision passes guardrails + an arbiter before the decision log

- name: Multi-agent content pipeline
  what: ingestion → drafting → fact-check & compliance → editing → SEO

- name: Multi-user local RAG service
  what: parallel ingestion & querying, CrossEncoder reranking, DB-grounded answers

- name: Intelligent document processing
  what: schema-driven (Pydantic) extraction from heterogeneous documents, offline-capable

- name: Email intelligence
  what: tasks & assignments extracted from email with generative AI + NER → JSON

- name: AI-assisted OKR & performance platform
  what: REST API with local-or-hosted LLM for prediction, risk analysis & KPI suggestions
```

### `~/tech-stack`

<p>
  <img src="https://img.shields.io/badge/Python-10275a?style=for-the-badge&logo=python&logoColor=3776AB" alt="Python">
  <img src="https://img.shields.io/badge/TypeScript-10275a?style=for-the-badge&logo=typescript&logoColor=3178C6" alt="TypeScript">
  <img src="https://img.shields.io/badge/JavaScript-10275a?style=for-the-badge&logo=javascript&logoColor=F7DF1E" alt="JavaScript">
  <img src="https://img.shields.io/badge/Go-10275a?style=for-the-badge&logo=go&logoColor=00ADD8" alt="Go">
  <img src="https://img.shields.io/badge/SQL-10275a?style=for-the-badge&logo=postgresql&logoColor=4169E1" alt="SQL">
</p>

<p>
  <img src="https://img.shields.io/badge/OpenAI-10275a?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI">
  <img src="https://img.shields.io/badge/Claude-10275a?style=for-the-badge&logo=anthropic&logoColor=D97757" alt="Claude">
  <img src="https://img.shields.io/badge/LangChain-10275a?style=for-the-badge&logo=langchain&logoColor=1C9C8C" alt="LangChain">
  <img src="https://img.shields.io/badge/Hugging_Face-10275a?style=for-the-badge&logo=huggingface&logoColor=FFD21E" alt="Hugging Face">
  <img src="https://img.shields.io/badge/Ollama-10275a?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama">
  <img src="https://img.shields.io/badge/vLLM-10275a?style=for-the-badge&logo=lightning&logoColor=58a6ff" alt="vLLM">
  <img src="https://img.shields.io/badge/MCP-10275a?style=for-the-badge&logo=modelcontextprotocol&logoColor=white" alt="MCP">
</p>

<p>
  <img src="https://img.shields.io/badge/FastAPI-10275a?style=for-the-badge&logo=fastapi&logoColor=009688" alt="FastAPI">
  <img src="https://img.shields.io/badge/Ray-10275a?style=for-the-badge&logo=ray&logoColor=028CF0" alt="Ray">
  <img src="https://img.shields.io/badge/Temporal-10275a?style=for-the-badge&logo=temporal&logoColor=white" alt="Temporal">
  <img src="https://img.shields.io/badge/PostgreSQL-10275a?style=for-the-badge&logo=postgresql&logoColor=4169E1" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/SQLite-10275a?style=for-the-badge&logo=sqlite&logoColor=4FA6DA" alt="SQLite">
  <img src="https://img.shields.io/badge/Prisma-10275a?style=for-the-badge&logo=prisma&logoColor=white" alt="Prisma">
</p>

<p>
  <img src="https://img.shields.io/badge/React-10275a?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React">
  <img src="https://img.shields.io/badge/Next.js-10275a?style=for-the-badge&logo=nextdotjs&logoColor=white" alt="Next.js">
  <img src="https://img.shields.io/badge/Electron-10275a?style=for-the-badge&logo=electron&logoColor=47848F" alt="Electron">
  <img src="https://img.shields.io/badge/Docker-10275a?style=for-the-badge&logo=docker&logoColor=2496ED" alt="Docker">
  <img src="https://img.shields.io/badge/GitHub_Actions-10275a?style=for-the-badge&logo=githubactions&logoColor=2088FF" alt="GitHub Actions">
  <img src="https://img.shields.io/badge/Linux-10275a?style=for-the-badge&logo=linux&logoColor=FCC624" alt="Linux">
</p>

---

<details>
<summary><b>🇹🇷 Türkçe özet</b></summary>
<br>

Merhaba, ben Mert. Yapay zekâ destekli yazılımlar geliştiriyorum: kaynak göstererek cevap veren **RAG** sistemleri, onay akışlı **çok ajanlı** mimariler ve verinin kullanıcının bilgisayarından hiç çıkmadığı **yerel (offline) yapay zekâ** araçları.

- **[MailRag](https://github.com/mertmmercan/MailRag):** İnternetsiz çalışan e-posta asistanı. Maillerine soru sor, Outlook gibi klasör ve kurallarla düzenle.
- **[Yazılım Ofisi](https://github.com/mertmmercan/yapay-zeka-yazilim-ofisi):** Kendi bilgisayarında çalışan, 3D ofis görünümlü yapay zekâ yazılım ekibi.

Şu an **GGSOFT**'ta *Paperwork* üzerinde Yazılım ve Yapay Zekâ Geliştiricisi olarak çalışıyorum.

Bana [LinkedIn](https://www.linkedin.com/in/mertmmercann) üzerinden ulaşabilirsin.

</details>

<img src="assets/footer.svg" width="100%" alt="">
