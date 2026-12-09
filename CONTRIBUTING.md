# Contributing

Thank you for helping maintain Awesome Latent Multi-Agent Systems. Suggestions, metadata corrections and improvements to the classification are welcome.

## What belongs here

A submission must satisfy both conditions:

1. **Multi-agent:** the paper designs, evaluates or analyzes a system with at least two collaborating logical agents. Shared model weights and one-way communication are allowed.
2. **Latent:** continuous representations play a substantive role in reasoning or cross-agent information exchange. Examples include soft embeddings, hidden activations, Transformer KV caches and learned communication codes.

Eligible mechanisms include agent-local continuous reasoning within a MAS, cross-agent exchange of internal representations, and cross-agent state reuse. Describe agent-local reasoning and inter-agent communication separately, according to where the latent states are used.

Analysis, negative results and safety studies are welcome when they directly investigate latent multi-agent systems.

## Choose a category

All papers sit under **Papers**, organized into the three state-origin categories below plus **Analysis and Safety**. Application domains are described within entries.

Classify the **inference-time source of the communicated states**, not the title, carrier, training target, or claimed speedup:

- **Context-Encoding State Transfer:** exposes states formed while reading existing inputs. Generic cross-agent reuse of shared-context caches belongs here.
- **Text-Generation State Transfer:** exposes states from discrete plan or reply generation, including decoding-to-prefill KV reuse. Discrete diffusion is a token-generation process; identify it explicitly.
- **Direct Latent-Message Generation:** produces continuous positions or dedicated continuation blocks without first producing the corresponding text. Include autoregressive latent rollout and parallel state writers.

A method can have more than one variant. Give the paper one full entry under its primary described mechanism and explain the other variants in that entry. Count publications once. A prompt-plus-latent KV cache belongs with direct generation when the new latent positions are the defining contribution. Compressing existing input states alone remains context encoding.

“KV”, “hidden”, “hybrid”, “heterogeneous”, “training-free”, “compression”, and “cache reuse” are attributes. Place domain-specific systems by their communication mechanism.

## Add an entry

Use this format, keeping the description to one or two concrete sentences:

```markdown
- **[Full Paper Title](PAPER_URL)** — **Short Name**.
  `YYYY-MM-DD` · Verified venue or arXiv · [Code](OFFICIAL_CODE_URL).
  Explain what the agents exchange, how the state is produced, and what the method changes.
  <sub>Carrier · Model compatibility · Training, where established</sub>
```

- Sort newest first within each category by arXiv **v1 submission date** (or acceptance/proceedings date for non-arXiv papers).
- List only accepted venues (labeling workshops and Findings explicitly); otherwise use `arXiv`.
- Prefer the paper landing page and official code, labeling unofficial or reference implementations explicitly.
- Preserve the paper's title (noting a different proceedings title when relevant).
- Distinguish training-free calibration, interface training, and full-model fine-tuning clearly.
- Keep summaries original and concise—avoid copying full abstracts, benchmark tables, or paper figures.

## Submit a change

Open a focused pull request, or use the paper-suggestion or correction issue form. Include a link to the **method section or code** that supports the classification, and briefly identify the participating agents. For a metadata change, link the source of the corrected date, title or venue.

Before submitting, check Markdown rendering, links, ordering, and duplicates. When adding or removing a paper, update the paper-count badge and the matching row in the Quick Index (matching the paper URL and order in `Papers`). Keep scratch files and generated previews out of the repository.
