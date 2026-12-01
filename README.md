<img src="assets/header.svg" width="100%" alt="Mert Mercan — Software &amp; AI Developer">

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=20&duration=3000&pause=900&color=A78BFA&background=1E1B4B&center=true&vCenter=true&width=640&lines=%24+building+RAG+pipelines+that+cite+their+sources;%24+orchestrating+multi-agent+systems;%24+running+local+LLMs+%E2%80%94+your+data+stays+yours;%24+shipping+AI+people+can+trust" alt="Typing SVG">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/location-İstanbul,_TR-1e1b4b?style=for-the-badge&logo=googlemaps&logoColor=a78bfa&labelColor=130f33" alt="İstanbul">
  <img src="https://img.shields.io/badge/now-GGSOFT_·_Paperwork-1e1b4b?style=for-the-badge&logo=githubactions&logoColor=a78bfa&labelColor=130f33" alt="GGSOFT">
  <a href="https://www.linkedin.com/in/mertmmercann"><img src="https://img.shields.io/badge/LinkedIn-mertmmercann-1e1b4b?style=for-the-badge&logo=linkedin&logoColor=0A66C2&labelColor=130f33" alt="LinkedIn"></a>
</p>

---

### `~/about-me`

```python
class MertMercan:
    role      = "Software & AI Developer"
    company   = "GGSOFT · Paperwork"
    location  = "İstanbul, Türkiye"
    languages = ["Türkçe", "English"]

    focus = {
        "rag":         "hybrid retrieval, reranking, grounded answers with citations",
        "agents":      "multi-agent orchestration, guardrails, human-in-the-loop",
        "local_first": "open models via Ollama / vLLM — data never leaves the device",
    }

    def motto(self) -> str:
        return "Ship AI people can trust."
```

### `~/experience`

| Period | Role | Company |
| :--- | :--- | :--- |
| **Feb 2026 — present** | AI & Software Developer | Paperwork · İstanbul |
| **Jul 2025 — Feb 2026** | Business Analyst | Paperwork · İstanbul |
| **Feb 2024 — Jun 2025** | AI Developer | Intellity Artificial Intelligence · İstanbul |

```yaml
- llm_solutions:  developing, testing and integrating LLM-based AI solutions into enterprise processes
- retrieval:      RAG, CAG and NER architectures for information retrieval, document analysis and Q&A
- model_work:     fine-tuning, model evaluation and performance optimisation on open & commercial LLMs
- agents:         AI agent architectures that run multi-step business processes autonomously
- orchestration:  agent orchestration, task management and decision mechanisms with LangGraph
- serving:        high-performance model services with vLLM to scale AI applications
- delivery:       containerisation, deployment and environment management with Docker
- engineering:    AI services, API integrations and automation in Python and C#
- data:           data modelling, data processing and AI data infrastructure on MSSQL & PostgreSQL
- bpm:            AI-assisted business processes, form development, process design on Paperwork BPM
- integration:    SAP, ERP and third-party system integrations for enterprise AI solutions
```

---

### `~/featured-projects`

<table>
<tr>
<td width="50%" valign="top">

<h4>
  <img src="https://img.shields.io/badge/📬-130f33?style=flat-square" height="20" alt="">
  <a href="https://github.com/mertmmercan/MailRag">MailRag</a>
</h4>

A fully **offline email assistant**. Sync over IMAP or import `.mbox`, organise with Outlook-style folders and rules, then ask questions in plain language and get answers with **clickable sources**.

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/SQLite_FTS5-003B57?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/Ollama-1e1b4b?style=flat-square" alt="Ollama">
  <img src="https://img.shields.io/badge/bge--m3-14b8a6?style=flat-square" alt="Embeddings">
</p>

```diff
+ hybrid search: SQLite FTS5 + bge-m3 embeddings (RRF)
+ local LLM via Ollama — no cloud, no API costs
+ Outlook-style folders, rules and smart filters
```

<a href="https://github.com/mertmmercan/MailRag"><img src="https://raw.githubusercontent.com/mertmmercan/MailRag/main/docs/ekran.png" width="100%" alt="MailRag"></a>

</td>
<td width="50%" valign="top">

<h4>
  <img src="https://img.shields.io/badge/🏢-130f33?style=flat-square" height="20" alt="">
  <a href="https://github.com/mertmmercan/yapay-zeka-yazilim-ofisi">Yazılım Ofisi</a>
</h4>

An **AI software team in a 3D office** on your own machine. A general-manager agent plans work for software, test and security departments; every plan, fix and release waits for **your approval**.

<p>
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" alt="JS">
  <img src="https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white" alt="Node.js">
  <img src="https://img.shields.io/badge/Claude_Code-D97757?style=flat-square&logo=anthropic&logoColor=white" alt="Claude Code">
  <img src="https://img.shields.io/badge/Multi--Agent-7c3aed?style=flat-square" alt="Multi-Agent">
</p>

```diff
+ general manager splits work across departments
+ human approval gates for plans, pushes and releases
+ secret scanning before every GitHub release
```

<a href="https://github.com/mertmmercan/yapay-zeka-yazilim-ofisi"><img src="https://raw.githubusercontent.com/mertmmercan/yapay-zeka-yazilim-ofisi/main/docs/ekran-goruntuleri/ofis.png" width="100%" alt="Yazılım Ofisi"></a>

</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top">

<h4>
  <img src="https://img.shields.io/badge/📦-130f33?style=flat-square" height="20" alt="">
  <a href="https://github.com/mertmmercan/ERPilot-AI">ERPilot-AI</a>
</h4>

**AI-assisted inventory management**. KPI dashboard, stock movements with audit history, and a Turkish-speaking assistant that answers stock questions — the LLM never writes SQL or computes numbers.

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Qwen_2.5-14b8a6?style=flat-square" alt="Qwen">
</p>

```diff
+ natural-language Q&A over inventory data
+ purchase suggestions & days-of-cover analysis
+ fully local — Ollama + PostgreSQL, CI with pytest
```

<a href="https://github.com/mertmmercan/ERPilot-AI"><img src="https://raw.githubusercontent.com/mertmmercan/ERPilot-AI/main/docs/screenshots/dashboard.png" width="100%" alt="ERPilot-AI"></a>

</td>
<td width="50%" valign="top">

<h4>
  <img src="https://img.shields.io/badge/💬-130f33?style=flat-square" height="20" alt="">
  <a href="https://github.com/mertmmercan/universal-chatbot">Universal Chatbot</a>
</h4>

**Sector-independent chatbot platform**. 10 industry templates, embeddable widget, RAG with file upload and DB connections. Self-hosted with React admin panel.

<p>
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/React-61DAFB?style=flat-square&logo=react&logoColor=black" alt="React">
  <img src="https://img.shields.io/badge/SQLite_FTS5-003B57?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite">
</p>

```diff
+ 10 sector templates with auto-translation
+ embeddable JS widget — one line to integrate
+ admin panel with live chat preview
```

<a href="https://github.com/mertmmercan/universal-chatbot"><img src="https://raw.githubusercontent.com/mertmmercan/universal-chatbot/master/docs/screenshots/dashboard.png" width="100%" alt="Universal Chatbot"></a>

</td>
</tr>
</table>

---

### `~/production-work`

<sub>Private codebases built for clients and employers.</sub>

<table>
<tr>
<td width="33%" align="center">
<br>
<img src="https://img.shields.io/badge/🛒-1e1b4b?style=for-the-badge" height="36" alt="">
<br><br>
<b>Multi-agent Decisioning</b>
<br>
<sub>E-commerce · RFM, LTV, churn,<br>bundling & win-back with<br>guardrails + arbiter</sub>
<br><br>
</td>
<td width="33%" align="center">
<br>
<img src="https://img.shields.io/badge/📝-1e1b4b?style=for-the-badge" height="36" alt="">
<br><br>
<b>Content Pipeline</b>
<br>
<sub>Ingestion → drafting →<br>fact-check & compliance →<br>editing → SEO</sub>
<br><br>
</td>
<td width="33%" align="center">
<br>
<img src="https://img.shields.io/badge/🔍-1e1b4b?style=for-the-badge" height="36" alt="">
<br><br>
<b>Local RAG Service</b>
<br>
<sub>Multi-user · parallel ingestion<br>CrossEncoder reranking<br>DB-grounded answers</sub>
<br><br>
</td>
</tr>
<tr>
<td width="33%" align="center">
<br>
<img src="https://img.shields.io/badge/📄-1e1b4b?style=for-the-badge" height="36" alt="">
<br><br>
<b>Document Processing</b>
<br>
<sub>Schema-driven (Pydantic)<br>extraction from heterogeneous<br>documents, offline-capable</sub>
<br><br>
</td>
<td width="33%" align="center">
<br>
<img src="https://img.shields.io/badge/📧-1e1b4b?style=for-the-badge" height="36" alt="">
<br><br>
<b>Email Intelligence</b>
<br>
<sub>Tasks & assignments extracted<br>with generative AI + NER<br>→ structured JSON</sub>
<br><br>
</td>
<td width="33%" align="center">
<br>
<img src="https://img.shields.io/badge/🎯-1e1b4b?style=for-the-badge" height="36" alt="">
<br><br>
<b>OKR & Performance</b>
<br>
<sub>REST API with local-or-hosted<br>LLM for prediction, risk<br>analysis & KPI suggestions</sub>
<br><br>
</td>
</tr>
</table>

---

### `~/skills`

<table>
<tr>
<td valign="top">

**AI & LLM**

<p>
  <img src="https://img.shields.io/badge/LLM-1e1b4b?style=flat-square&labelColor=130f33" alt="LLM">
  <img src="https://img.shields.io/badge/RAG-1e1b4b?style=flat-square&labelColor=130f33" alt="RAG">
  <img src="https://img.shields.io/badge/CAG-1e1b4b?style=flat-square&labelColor=130f33" alt="CAG">
  <img src="https://img.shields.io/badge/Fine--Tuning-1e1b4b?style=flat-square&labelColor=130f33" alt="Fine-Tuning">
  <img src="https://img.shields.io/badge/AI_Agents-1e1b4b?style=flat-square&labelColor=130f33" alt="AI Agents">
  <img src="https://img.shields.io/badge/NER-1e1b4b?style=flat-square&labelColor=130f33" alt="NER">
  <img src="https://img.shields.io/badge/LangGraph-1e1b4b?style=flat-square&logo=langchain&logoColor=1C9C8C&labelColor=130f33" alt="LangGraph">
  <img src="https://img.shields.io/badge/vLLM-1e1b4b?style=flat-square&logo=lightning&logoColor=a78bfa&labelColor=130f33" alt="vLLM">
  <img src="https://img.shields.io/badge/PyTorch-1e1b4b?style=flat-square&logo=pytorch&logoColor=EE4C2C&labelColor=130f33" alt="PyTorch">
  <img src="https://img.shields.io/badge/TensorFlow-1e1b4b?style=flat-square&logo=tensorflow&logoColor=FF6F00&labelColor=130f33" alt="TensorFlow">
  <img src="https://img.shields.io/badge/Pandas-1e1b4b?style=flat-square&logo=pandas&logoColor=white&labelColor=130f33" alt="Pandas">
</p>

</td>
<td valign="top">

**Software & Dev**

<p>
  <img src="https://img.shields.io/badge/Python-1e1b4b?style=flat-square&logo=python&logoColor=3776AB&labelColor=130f33" alt="Python">
  <img src="https://img.shields.io/badge/C%23-1e1b4b?style=flat-square&labelColor=130f33" alt="C#">
  <img src="https://img.shields.io/badge/.NET-1e1b4b?style=flat-square&logo=dotnet&logoColor=512BD4&labelColor=130f33" alt=".NET">
  <img src="https://img.shields.io/badge/JavaScript-1e1b4b?style=flat-square&logo=javascript&logoColor=F7DF1E&labelColor=130f33" alt="JavaScript">
  <img src="https://img.shields.io/badge/TypeScript-1e1b4b?style=flat-square&logo=typescript&logoColor=3178C6&labelColor=130f33" alt="TypeScript">
  <img src="https://img.shields.io/badge/React-1e1b4b?style=flat-square&logo=react&logoColor=61DAFB&labelColor=130f33" alt="React">
  <img src="https://img.shields.io/badge/SQL-1e1b4b?style=flat-square&logo=postgresql&logoColor=4169E1&labelColor=130f33" alt="SQL">
  <img src="https://img.shields.io/badge/Docker-1e1b4b?style=flat-square&logo=docker&logoColor=2496ED&labelColor=130f33" alt="Docker">
</p>

</td>
</tr>
<tr>
<td valign="top">

**Database & BPM**

<p>
  <img src="https://img.shields.io/badge/Paperwork_BPM-1e1b4b?style=flat-square&labelColor=130f33" alt="Paperwork BPM">
  <img src="https://img.shields.io/badge/Microsoft_SQL-1e1b4b?style=flat-square&labelColor=130f33" alt="Microsoft SQL">
  <img src="https://img.shields.io/badge/PostgreSQL-1e1b4b?style=flat-square&logo=postgresql&logoColor=4169E1&labelColor=130f33" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/SQLite-1e1b4b?style=flat-square&logo=sqlite&logoColor=003B57&labelColor=130f33" alt="SQLite">
  <img src="https://img.shields.io/badge/Power_BI-1e1b4b?style=flat-square&labelColor=130f33" alt="Power BI">
</p>

</td>
<td valign="top">

**Infrastructure**

<p>
  <img src="https://img.shields.io/badge/Active_Directory-1e1b4b?style=flat-square&labelColor=130f33" alt="Active Directory">
  <img src="https://img.shields.io/badge/Network_Mgmt-1e1b4b?style=flat-square&labelColor=130f33" alt="Network Management">
  <img src="https://img.shields.io/badge/Sys_Admin-1e1b4b?style=flat-square&labelColor=130f33" alt="System Administration">
  <img src="https://img.shields.io/badge/IAM-1e1b4b?style=flat-square&labelColor=130f33" alt="Identity and Access">
  <img src="https://img.shields.io/badge/Agile_·_Scrum-1e1b4b?style=flat-square&labelColor=130f33" alt="Agile Scrum">
</p>

</td>
</tr>
</table>

---

<details>
<summary><b>🇹🇷 Türkçe özet</b></summary>
<br>

Merhaba, ben Mert. Yapay zekâ destekli yazılımlar geliştiriyorum: kaynak göstererek cevap veren **RAG** sistemleri, onay akışlı **çok ajanlı** mimariler ve verinin kullanıcının bilgisayarından hiç çıkmadığı **yerel (offline) yapay zekâ** araçları.

**Deneyim**

| Dönem | Rol | Şirket |
| :--- | :--- | :--- |
| **Şub 2026 — devam ediyor** | Yapay Zekâ & Yazılım Geliştirme | Paperwork · İstanbul |
| **Tem 2025 — Şub 2026** | İş Analisti | Paperwork · İstanbul |
| **Şub 2024 — Haz 2025** | Yapay Zekâ Geliştirici | Intellity Artificial Intelligence · İstanbul |

**Açık kaynak projelerim**

- **[MailRag](https://github.com/mertmmercan/MailRag):** İnternetsiz çalışan e-posta asistanı. Maillerine soru sor, Outlook gibi klasör ve kurallarla düzenle.
- **[Yazılım Ofisi](https://github.com/mertmmercan/yapay-zeka-yazilim-ofisi):** Kendi bilgisayarında çalışan, 3D ofis görünümlü yapay zekâ yazılım ekibi.
- **[ERPilot-AI](https://github.com/mertmmercan/ERPilot-AI):** Yerel yapay zekâ destekli stok yönetim sistemi. Streamlit + PostgreSQL + Ollama.
- **[Universal Chatbot](https://github.com/mertmmercan/universal-chatbot):** Sektör-bağımsız, self-hosted chatbot platformu. 10 şablon, embed widget, React admin panel.

Bana [LinkedIn](https://www.linkedin.com/in/mertmmercann) üzerinden ulaşabilirsin.

</details>

<img src="assets/footer.svg" width="100%" alt="">
