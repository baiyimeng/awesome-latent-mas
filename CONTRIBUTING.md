# Contributing

[Suggest a paper](https://github.com/baiyimeng/awesome-latent-mas/issues/new?template=suggest-paper.yml), [report a correction](https://github.com/baiyimeng/awesome-latent-mas/issues/new?template=report-correction.yml) or open a focused pull request. Please link the method section, experiment or implementation that supports your change.

## Scope

We cover systems with at least two collaborating agents where continuous representations play a substantive role in reasoning, communication or state reuse. Shared weights and one-way communication are welcome, as are empirical audits, negative results and safety studies.

## Choose a section

Trace the message at inference time. What did the sender compute, what crossed the boundary and what did the receiver already know?

- **Context-Encoding State Transfer** — States from reading existing inputs, including reuse of shared context.
- **Text-Generation State Transfer** — States produced while generating a discrete plan or reply, including discrete diffusion and reuse of upstream decoding caches.
- **Direct Latent-Message Generation** — New continuous positions or blocks generated without first decoding the corresponding text.
- **Analysis and Safety** — Studies of how a system works, when it helps or what risks it introduces.

A KV cache can carry any of the three sources. Compressing existing states preserves their origin. A writer that synthesizes new continuation states belongs under Direct. For agent-local reasoning, distinguish the internal steps from any text sent to another agent.

Give each paper one entry under its main mechanism. In the index use `/` for alternatives (Interlat’s base and compressed senders) and `+` for sources combined in one message (CacheBack). Identify which variant, agent pair or implementation each claim describes.

## Add an entry

```markdown
- **[Full paper title](PAPER_URL)**<br>
  `YYYY-MM-DD` · Venue or arXiv · [Code](CODE_URL)<br>
  Describe the exchange or the experiment in one or two sentences.
```

- Sort each section by arXiv v1 date, newest first. Label acceptance or proceedings dates when no preprint is available.
- Keep the original title. If the method name is missing, introduce it in the description. List only verified venues and identify workshops and Findings.
- Prefer official implementations. Label reference or unofficial code, weights and archived artifacts explicitly. Omit unavailable links.
- Add one matching row to the appropriate Quick Index table in the same order and update the count badge. For methods, record the pairing tested and any training, calibration or profiling. For studies, state the system and the question. Use `—` for unknown fields.

Preview the Markdown and run `python3 -I .github/scripts/check_readme.py` from the repository root to check the count, index order and local links.
