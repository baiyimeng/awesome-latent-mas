# Awesome Latent Multi-Agent Systems [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

Papers on **latent reasoning and communication** in multi-agent systems built with LLMs and VLMs.

[![Papers](https://img.shields.io/badge/papers-45-2563eb)](#papers) [![Last commit](https://img.shields.io/github/last-commit/baiyimeng/awesome-latent-mas/main)](https://github.com/baiyimeng/awesome-latent-mas/commits/main/)

[Taxonomy](#taxonomy) · [Quick index](#quick-index) · [Papers](#papers) · [Analysis and safety](#analysis-and-safety) · [Resources](#resources) · [Contributing](#contributing)

## Taxonomy

**Where do the shared states come from at inference time?** All three paths can transfer a key–value (KV) cache.

![Three sources of KV states. C2C encodes inputs, Agent Primitives decodes tokens, and LatentMAS and Thought Blocks generate continuous states sequentially or in parallel.](assets/communication-paths.svg)

- [**Context**](#context-encoding-state-transfer) — Share states from reading a document, image or conversation.
- [**Text**](#text-generation-state-transfer) — Share states produced while generating a discrete plan or reply.
- [**Direct**](#direct-latent-message-generation) — Generate continuous states without first writing the corresponding text.

## Quick Index

<!-- paper-index:start -->
<details>
<summary>Compare methods by message, model pairing, training and code</summary>

In **Path**, `/` separates variants and `+` combines sources. **Models** shows tested pairings or interface requirements. Calibration and profiling need no gradient updates. `—` means unspecified or unavailable.

| Paper | Path | Message | Models | Setup | Code |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Thinking is Talking](https://arxiv.org/abs/2612.16395) | Context / Text | Recurrent states | Same | None | — |
| [Universal Neuralese](https://arxiv.org/abs/2612.08683) | Context | KV with optional text | Cross-family | Translator | [Code](https://github.com/Ayan-Bandyopadhyay/neuralese-swarms) |
| [PreLat](https://arxiv.org/abs/2612.02983) | Context | Soft prefix | Cross-family | LoRA + adapter | — |
| [Latent-Lens (vision)](https://arxiv.org/abs/2610.41751) | Context | Visual soft prefix | VLM → SLM | Projector + LoRA | — |
| [XKV](https://arxiv.org/abs/2608.20617) | Context | KV | Cross-family | Translator | — |
| [XBridge](https://arxiv.org/abs/2608.11676) | Context | Hidden states + lexical anchors | Cross-family | Bridge | [Code](https://github.com/WooseongYang/XBridge) |
| [Dense Latent Communication](https://arxiv.org/abs/2606.13594) | Context | KV | Cross-family | Adapter | — |
| [LCF / LCF-X](https://arxiv.org/abs/2605.22863) | Context | KV | Cross-model / same | Translator | — |
| [LRAgent](https://arxiv.org/abs/2602.01053) | Context | KV reuse | Shared base | LoRA adapters | [Code](https://github.com/hjeon2k/LRAgent) |
| [Q-KVComm](https://arxiv.org/abs/2512.17914) | Context | Quantized KV + text | — | Calibration | — |
| [KVCOMM (Ye et al.)](https://arxiv.org/abs/2510.12872) | Context | KV reuse | Same | None | [Code](https://github.com/FastMAS/KVCOMM) |
| [C2C](https://arxiv.org/abs/2510.03215) | Context | KV fusion | Cross-model | Projector | [Code](https://github.com/thu-nics/C2C) |
| [KVComm (Shi et al.)](https://arxiv.org/abs/2510.03346) | Context | Selected KV layers | Shared base | Calibration | [Code](https://github.com/Zephyroam/KVComm) |
| [AC](https://arxiv.org/abs/2501.14082) | Context / Text | Activation | Cross-family | Optional map | — |
| [DroidSpeak](https://arxiv.org/abs/2411.02820) | Context | KV reuse | Shared base | Profiling | — |
| [StateBridge](https://arxiv.org/abs/2608.13317) | Text | Soft prefix | Same | None | [Code](https://github.com/YanwenPneg/StateBridge) |
| [KV-PRM](https://arxiv.org/abs/2607.09153) | Text | KV | Same / cross-model | Verifier | [Code](https://github.com/KrumperIsOK/KV-PRM) |
| [CondenseFlow](https://aclanthology.org/2026.findings-acl.669/) | Text | Compressed KV + text | Matching KV shape | Probes | [Code](https://github.com/xxy33/condenseflow) |
| [Parallel-Synthesis](https://arxiv.org/abs/2606.14672) | Text | Branch KV | Shared base | Mapper + LoRA | [Code](https://github.com/Graph-COM/Parallel-Synthesis) |
| [Latent-DARM](https://arxiv.org/abs/2603.09184) | Text | Plan embeddings | Diffusion → AR | Projector | — |
| [RelayCaching](https://arxiv.org/abs/2603.13289) | Text | KV reuse | Same | Profiling | [Code](https://github.com/YingshengGeng/RelayCaching) |
| [Agent Primitives](https://arxiv.org/abs/2602.03695) | Text | KV | Same | None | [Reference](https://github.com/haibojin001/AgentPrimitives) |
| [Interlat](https://arxiv.org/abs/2511.09149) | Text / Direct | Soft prefix | Cross-family (base) | Adapter or sender | [Code](https://github.com/XiaoDu-flying/Interlat) |
| [ThoughtComm](https://arxiv.org/abs/2510.20733) | Text | Latent prefix + text | Same | Autoencoder | [Unofficial](https://github.com/AUMEZAK/thoughtcomm) |
| [SDE](https://arxiv.org/abs/2506.19209) | Text | State deltas + text | Same | Layer selection | [Code](https://github.com/LittleDinoC/StateDelta) |
| [SelectKV / HyLaMAS](https://arxiv.org/abs/2610.37779) | Direct | KV / hybrid states | Same | None | [SelectKV](https://github.com/mliao2710/SelectKV) · [HyLaMAS](https://github.com/aaron-sz/HyLaMAS) |
| [Thought Blocks](https://arxiv.org/abs/2610.23056) | Direct | Parallel KV blocks | Shared base | Writer | — |
| [CacheBack](https://arxiv.org/abs/2609.32046) | Direct + Context | Query → vectors | Same | None | [Code](https://github.com/agentcacheback/cacheback) |
| [KITE](https://arxiv.org/abs/2610.08820) | Direct | Single-layer KV | Same | Calibration | — |
| [LaMAR](https://doi.org/10.1145/3832783.3837423) | Direct | KV + text bridge | Same | — | [Artifact](https://doi.org/10.5281/zenodo.21399614) |
| [LatentDx](https://arxiv.org/abs/2606.13945) | Direct | KV / embeddings | Same / cross-family | Distiller / projector | [Code](https://github.com/AlexandreWANG915/LatentDx) |
| [HyLaT](https://arxiv.org/abs/2605.25421) | Direct | Embeddings + text | Same / cross-family | LoRA, optional map | [Code](https://github.com/xymou/hylat) |
| [RecursiveMAS](https://arxiv.org/abs/2604.25917) | Direct | Latent embeddings | Cross-family | Links | [Code](https://github.com/RecursiveMAS/RecursiveMAS) |
| [DiffMAS](https://arxiv.org/abs/2604.21794) | Direct | Growing KV trace | Same | LoRA | — |
| [Less Latent / OBF](https://arxiv.org/abs/2604.13349) | Direct | Pruned KV | Same | None | [Code](https://github.com/markli404/When-Less-Latent-Leads-to-Better-Relay) |
| [Vision Wormhole](https://arxiv.org/abs/2602.15382) | Direct | Universal tokens | Cross-family | Codec + alignment | — |
| [LatentMAS](https://arxiv.org/abs/2511.20639) | Direct | Layer-wise KV | Same | None | [Code](https://github.com/Gen-Verse/LatentMAS) |
| [CIPHER](https://arxiv.org/abs/2310.06272) | Direct | Soft embeddings | Shared tokenizer | None | [Unofficial](https://github.com/chaudatascience/cipher_multiagent_debate) |

</details>

<details>
<summary>Compare analysis and safety studies by research question</summary>

| Study | System or interface | Research question | Code |
| :--- | :--- | :--- | :--- |
| [AgentEcho](https://arxiv.org/abs/2612.24280) | Verbatim text, summaries, same-model KV, LatentMAS | Does sending only evidence the receiver lacks improve text and latent relays? | [Code](https://github.com/EonHao/AgentEcho) |
| [CHASM](https://arxiv.org/abs/2611.34278) | Cross-model KV | Does a cache handoff change safety behavior? | — |
| [LatentLens (audit)](https://arxiv.org/abs/2611.31582) | LatentMAS | What does the latent interface add to the agent prompts? | — |
| [Safety of Latent Communication](https://arxiv.org/abs/2609.39788) | Learned links | Can training a link change frozen agents’ safety? | [Code](https://github.com/moosec-lab/Latent-Safety) |
| [Beyond the Transcript / VLA](https://arxiv.org/abs/2608.19161) | Auction agents | Can monitoring detect covert coordination? | — |
| [When Does Latent Communication Pay?](https://arxiv.org/abs/2608.04893) | LatentMAS, C2C, KVComm | When does the receiver use private evidence? | — |
| [Do Latent Channels Actually Communicate?](https://arxiv.org/abs/2607.26773) | LatentMAS | Does another agent outperform a receiver generating its own message? | — |

</details>
<!-- paper-index:end -->

## Papers

Newest first within each section. Dates follow the first arXiv submission unless marked otherwise.

### Context-Encoding State Transfer

[KVCOMM (Ye et al.)](https://arxiv.org/abs/2510.12872) reuses computation for text both agents see. [KVComm (Shi et al.)](https://arxiv.org/abs/2510.03346) passes evidence the receiver may lack.

- **[Thinking is Talking: Looped Transformers Natively Support Latent Communication](https://arxiv.org/abs/2612.16395)**<br>
  `2026-12-10` · arXiv<br>
  NLC-Direct transfers recurrent states from the original prompt between copies of a looped transformer. NLC-Generated uses states from decoded reasoning instead.

- **[Universal Neuralese: Cross-Family KV-Cache Communication for Multi-Agent LLM Swarms](https://arxiv.org/abs/2612.08683)**<br>
  `2026-12-05` · arXiv · [Code](https://github.com/Ayan-Bandyopadhyay/neuralese-swarms)<br>
  A translator turns pooled document states into receiver KV. A hybrid variant also copies up to 16 words from the source.

- **[PreLat: Prefill States as Latent Messages Between Model Families](https://arxiv.org/abs/2612.02983)**<br>
  `2026-12-02` · arXiv<br>
  The sender encodes a question and private evidence in one pass. A learned adapter compresses the states into a soft prefix for a frozen model from another family.

- **[Latent-Lens: Visual Perception in Small Language Models Through Latent Communication](https://arxiv.org/abs/2610.41751)**<br>
  `2026-10-30` · [NeurIPS 2026](https://www.microsoft.com/en-us/research/publication/latent-lens-visual-perception-in-small-language-models-through-latent-communication/)<br>
  A vision–language model pools image and question states across three depth ranges. A projector turns them into soft prefixes for a small text model.

- **[Dual-Cache Latent Space Communication between Heterogeneous Language Models](https://arxiv.org/abs/2608.20617)**<br>
  `2026-08-20` · arXiv<br>
  **XKV** pools both agents’ caches when each sees part of the evidence. Each receiver position queries the joint memory for its own KV update.

- **[XBridge: Entity-Grounded Latent Bridge for Heterogeneous LLM Communication](https://arxiv.org/abs/2608.11676)**<br>
  `2026-08-12` · NeurIPS 2026 · [Code](https://github.com/WooseongYang/XBridge) · [Weights](https://huggingface.co/wyangw/xbridge-llama2qwen)<br>
  The receiver reads all source tokens as lexical anchors and attends to sender hidden states separately. [PreLat](https://arxiv.org/pdf/2612.02983#page=20) keeps the anchors fixed while swapping the hidden states.

- **[See What I See, Know What I Think: Dense Latent Communication Across Heterogeneous Agents](https://arxiv.org/abs/2606.13594)**<br>
  `2026-06-11` · arXiv<br>
  A learned adapter aligns KV across models. In one experiment, two senders encode separate documents before the receiver sees the question.

- **[Latent Cache Flow: Model-to-Model Communication Without Text](https://arxiv.org/abs/2605.22863)**<br>
  `2026-05-19` · [ICML 2026 AdaptFM Workshop](https://openreview.net/pdf/ad6e6d97d3d8d92825fa0d2d26b8e6caea4bcd64.pdf)<br>
  **LCF** aligns keys and values at matching input positions across models. **LCF-X** pools private context without position matching and was tested on two instances of the same model.

- **[LRAgent: Efficient KV Cache Sharing for Multi-LoRA LLM Agents](https://arxiv.org/abs/2602.01053)**<br>
  `2026-02-01` · ICML 2026 · [Code](https://github.com/hjeon2k/LRAgent)<br>
  Agents with different LoRA adapters reuse the base model’s KV. Tying their down-projections lets them share the low-rank cache too.

- **[Q-KVComm: Efficient Multi-Agent Communication Via Adaptive KV Cache Compression](https://arxiv.org/abs/2512.17914)**<br>
  `2025-11-27` · [ICMSCI 2026](https://doi.org/10.1109/ICMSCI67830.2026.11469367)<br>
  The sender quantizes selected KV layers and sends key facts as text. Cross-model transfer uses calibrated cache statistics.

- **[KVCOMM: Online Cross-context KV-cache Communication for Efficient LLM-based Multi-agent Systems](https://arxiv.org/abs/2510.12872)**<br>
  `2025-10-14` · NeurIPS 2025 · [Code](https://github.com/FastMAS/KVCOMM)<br>
  **Ye et al.** reuse KV for repeated text under different role prompts. An online pool of examples estimates how the new prefix changes the cache.

- **[Cache-to-Cache: Direct Semantic Communication Between Large Language Models](https://arxiv.org/abs/2510.03215)**<br>
  `2025-10-03` · ICLR 2026 · [Code](https://github.com/thu-nics/C2C)<br>
  **C2C** projects and fuses prompt KV from two models reading aligned inputs. T-C2C adds a generated explanation.

- **[KVComm: Enabling Efficient LLM Communication through Selective KV Sharing](https://arxiv.org/abs/2510.03346)**<br>
  `2025-10-02` · ICLR 2026 · [Code](https://github.com/Zephyroam/KVComm)<br>
  **Shi et al.** select layers of a document’s KV cache for an agent that sees the question. The sender can pass evidence without drafting an answer.

- **[Communicating Activations Between Language Model Agents](https://arxiv.org/abs/2501.14082)**<br>
  `2025-01-23` · [ICML 2025](https://proceedings.mlr.press/v267/ramesh25a.html)<br>
  **AC** injects one model’s intermediate activation into another, optionally through a learned map. A variant takes the activation after generating a reasoning trace.

- **[DroidSpeak: KV Cache Sharing for Cross-LLM Communication and Multi-LLM Serving](https://arxiv.org/abs/2411.02820)**<br>
  `2024-11-05` · [NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/liu-yuhan)<br>
  Fine-tuned variants of a shared base model reuse prefix KV and recompute selected layer ranges. The MetaGPT case pairs a coder with a tester.

### Text-Generation State Transfer

[RelayCaching](https://arxiv.org/abs/2603.13289) reuses a reply’s KV for the next agent’s prefill. [KV-PRM](https://arxiv.org/abs/2607.09153) uses it to score a reasoning step.

- **[StateBridge: Training-free Hidden-state Alignment for Latent Communication in LLM Multi-Agent Systems](https://arxiv.org/abs/2608.13317)**<br>
  `2026-08-13` · COLM 2026 · [Code](https://github.com/YanwenPneg/StateBridge)<br>
  A closed-form transform aligns hidden states from the decoded reply with token embeddings. The receiver reads the result as a soft prefix.

- **[KV-PRM: Efficient Process Reward Modeling via KV-Cache Transfer for Multi-Agent Test-Time Scaling](https://arxiv.org/abs/2607.09153)**<br>
  `2026-07-10` · NeurIPS 2026 · [Code](https://github.com/KrumperIsOK/KV-PRM)<br>
  A LoRA verifier scores a generated reasoning trace using its cached KV and one extra token. A trained mapper supports a different verifier architecture.

- **[CondenseFlow: Scalable Latent Space Collaboration via Semantic Compression for Multi-Agent Systems](https://aclanthology.org/2026.findings-acl.669/)**<br>
  `2026-07 (proceedings)` · Findings of ACL 2026 · [Code](https://github.com/xxy33/condenseflow)<br>
  Learned probes compress KV [after token generation](https://github.com/xxy33/condenseflow/blob/5540c279e18fb1cbf1d2b66178970ffee8e4893e/src/models/ltc_wrapper.py#L116-L154). The [released pipeline](https://github.com/xxy33/condenseflow/blob/5540c279e18fb1cbf1d2b66178970ffee8e4893e/src/pipelines/standard_pipeline.py#L95-L113) also passes the reply text.

- **[Towards Direct Latent-Space Synthesis for Parallel Branches in LLM-Agent Workflows](https://arxiv.org/abs/2606.14672)**<br>
  `2026-06-12` · NeurIPS 2026 · [Code](https://github.com/Graph-COM/Parallel-Synthesis) · [Weights](https://huggingface.co/Graph-COM/Parallel-Synthesis-qwen3-14B)<br>
  **Parallel-Synthesis** realigns KV positions across independent worker replies. A trained mapper and a LoRA adapter let the synthesizer read the branches together.

- **[Latent-DARM: Bridging Discrete Diffusion And Autoregressive Models For Reasoning](https://arxiv.org/abs/2603.09184)**<br>
  `2026-03-10` · [ICLR 2026 LIT Workshop](https://www.microsoft.com/en-us/research/publication/latent-darm-bridging-discrete-diffusion-and-autoregressive-models-for-reasoning/)<br>
  A discrete diffusion planner sends hidden states from its final denoising step through a learned projector to an autoregressive executor.

- **[RelayCaching: Accelerating LLM Collaboration via Decoding KV Cache Reuse](https://arxiv.org/abs/2603.13289)**<br>
  `2026-02-28` · ICML 2026 · [Code](https://github.com/YingshengGeng/RelayCaching)<br>
  The downstream agent reuses KV from the sender’s decoded reply during prefill and selectively recomputes positions affected by the new prefix.

- **[Agent Primitives: Reusable Latent Building Blocks for Multi-Agent Systems](https://arxiv.org/abs/2602.03695)**<br>
  `2026-02-03` · [ICML 2026](https://dream.ischool.illinois.edu/blogs/agent_primitives.html) · [Reference implementation](https://github.com/haibojin001/AgentPrimitives)<br>
  Review, voting and planning operators pass KV for both the prompt and the decoded response. The agents exchanging caches share a model.

- **[Enabling Agents to Communicate Entirely in Latent Space](https://arxiv.org/abs/2511.09149)**<br>
  `2025-11-12` · ACL 2026 · [Code](https://github.com/XiaoDu-flying/Interlat)<br>
  **Interlat** passes hidden states from a decoded plan to an actor, including across model families. Its compressed sender generates a short continuous message directly.

- **[Thought Communication in Multiagent Collaboration](https://arxiv.org/abs/2510.20733)**<br>
  `2025-10-23` · NeurIPS 2025 Spotlight · [Unofficial implementation](https://github.com/AUMEZAK/thoughtcomm)<br>
  **ThoughtComm** separates shared and private factors in debate responses. Each agent receives a tailored latent prefix alongside the written replies.

- **[Augmenting Multi-Agent Communication with State Delta Trajectory](https://arxiv.org/abs/2506.19209)**<br>
  `2025-06-24` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.518/) · [Code](https://github.com/LittleDinoC/StateDelta)<br>
  **SDE** sends a reply with the change in hidden state between successive tokens. The receiver adds those differences at matching positions.

### Direct Latent-Message Generation

[LatentMAS](https://arxiv.org/abs/2511.20639) generates latent steps one at a time. [Thought Blocks](https://arxiv.org/abs/2610.23056) writes a whole block in parallel.

- **[Selective and Hybrid-State Communication for Latent Multi-Agent Systems](https://arxiv.org/abs/2610.37779)**<br>
  `2026-10-27` · [NeurIPS 2026 Resource-Aware Agentic AI Workshop](https://resource-aware-workshop.github.io/) · [SelectKV code](https://github.com/mliao2710/SelectKV) · [HyLaMAS code](https://github.com/aaron-sz/HyLaMAS)<br>
  **SelectKV** protects inherited KV and prunes new prompt and latent positions. **HyLaMAS** transfers attention KV plus recurrent and convolution states from Gated DeltaNet layers.

- **[Thought Blocks: Non-Autoregressive Latent Communication for Multi-Agent Systems via Trajectory-to-State Compilation](https://arxiv.org/abs/2610.23056)**<br>
  `2026-10-16` · arXiv<br>
  A writer learns from a teacher’s latent trajectory and constructs a block of continuation KV in parallel at inference time.

- **[Receiver-Conditioned Latent Communication gives 94% CacheBack](https://arxiv.org/abs/2609.32046)**<br>
  `2026-09-25` · arXiv · [Code](https://github.com/agentcacheback/cacheback)<br>
  In the [paper](https://arxiv.org/pdf/2609.32046#page=17), the receiver’s query selects input positions to send alongside 40 latent steps. The receiver rebuilds KV from these vectors. The [SDK](https://github.com/agentcacheback/cacheback/blob/main/docs/api.md#reasoning) also supports input-only transfer.

- **[Task-Oriented Key-Layer KV Communication for Efficient Latent Multi-Agent Collaboration](https://arxiv.org/abs/2610.08820)**<br>
  `2026-09-24` · arXiv<br>
  Agents share the KV layer that best preserves the receiver’s decoding trajectory and start latent reasoning at that layer.

- **[LaMAR: Latent Multi-agent Collaboration via KV-Cache Communication for Automated Program Repair](https://doi.org/10.1145/3832783.3837423)**<br>
  `2026-06-18 (accepted)` · [ASE 2026](https://conf.researchr.org/details/ase-2026/ase-2026-research-track/127/LaMAR-Latent-Multi-agent-Collaboration-via-KV-Cache-Communication-for-Automated-Prog) · [Artifact](https://doi.org/10.5281/zenodo.21399614)<br>
  Agents exchange latent KV within the bug analysis and repair chains. Between chains, a structured text report is the default and direct KV transfer is optional.

- **[LatentDx: Latent Multi-Agent Communication for Cross-Hospital Rare-Disease Diagnosis](https://arxiv.org/abs/2606.13945)**<br>
  `2026-06-11` · arXiv · [Code](https://github.com/AlexandreWANG915/LatentDx)<br>
  Hospital agents encode local evidence into latent blocks. LatentDx-H sends KV to a host with the same backbone. LatentDx-X projects states into another model’s input space.

- **[HyLaT: Efficient Multi-Agent Communication via Hybrid Latent-Text Protocol](https://arxiv.org/abs/2605.25421)**<br>
  `2026-05-25` · arXiv · [Code](https://github.com/xymou/hylat)<br>
  Each turn pairs a continuous message with a short written conclusion. Removing text only from intermediate turns lowers average accuracy in the authors’ ablation.

- **[Recursive Multi-Agent Systems](https://arxiv.org/abs/2604.25917)**<br>
  `2026-04-28` · [NeurIPS 2026](https://recursivemas.github.io/) · [Code](https://github.com/RecursiveMAS/RecursiveMAS)<br>
  **RecursiveMAS** uses one learned link for latent reasoning within each agent and another for transfer between agents. The last agent feeds the first on the next round.

- **[Learning to Communicate: Toward End-to-End Optimization of Multi-Agent Language Systems](https://arxiv.org/abs/2604.21794)**<br>
  `2026-04-23` · arXiv<br>
  **DiffMAS** trains agents jointly with LoRA. Each role appends latent KV to a shared trace that the final solver reads.

- **[When Less Latent Leads to Better Relay: Information-Preserving Compression for Latent Multi-Agent LLM Collaboration](https://arxiv.org/abs/2604.13349)**<br>
  `2026-04-14` · arXiv · [Code](https://github.com/markli404/When-Less-Latent-Leads-to-Better-Relay)<br>
  **Orthogonal BackFill (OBF)** keeps the latent rollout and compresses prompt KV. It adds orthogonal residuals from discarded values to the retained ones.

- **[Vision Wormhole: Latent-Space Communication in Heterogeneous Multi-Agent Systems](https://arxiv.org/abs/2602.15382)**<br>
  `2026-02-17` · arXiv<br>
  A codec compresses latent steps into shared tokens. A receiving vision–language model reads them through the input positions normally used for an image.

- **[Latent Collaboration in Multi-Agent Systems](https://arxiv.org/abs/2511.20639)**<br>
  `2025-11-25` · ICML 2026 Spotlight · [Code](https://github.com/Gen-Verse/LatentMAS)<br>
  **LatentMAS** feeds aligned hidden states back into each agent and passes KV for the prompt and new latent steps to the next. See [controlled comparisons](#analysis-and-safety).

- **[Let Models Speak Ciphers: Multiagent Debate through Embeddings](https://arxiv.org/abs/2310.06272)**<br>
  `2023-10-10` · ICLR 2024 · [Unofficial implementation](https://github.com/chaudatascience/cipher_multiagent_debate)<br>
  **CIPHER** replaces token sampling with probability-weighted embeddings. Debaters with a shared tokenizer can use the receiver’s embedding table even when their weights differ.

### Analysis and Safety

[Control for agent prompts](https://arxiv.org/abs/2611.31582) → [Swap messages across examples](https://arxiv.org/abs/2608.04893) → [Test whether a separate sender helps](https://arxiv.org/abs/2607.26773)

- **[More Agents, More Echo: Why LLM Multi-Agent Systems Overlook What Only One Agent Knows](https://arxiv.org/abs/2612.24280)**<br>
  `2026-12-15` · arXiv · [Code](https://github.com/EonHao/AgentEcho)<br>
  **AgentEcho** filters out facts the receiver already has before relaying text, same-model KV caches, or LatentMAS-style messages. In the synthetic Gemma relay, filtering improves both verbatim text and full KV; filtered text still scores higher.

- **[Latent-in-the-Middle: On the Security of Cross-Model Latent Communication in Multi-Agent Systems](https://arxiv.org/abs/2611.34278)**<br>
  `2026-11-25` · arXiv<br>
  **CHASM** compares native inference with cross-model KV transfer and evaluates a receiver-side guard for both safety and utility.

- **[LatentLens: Rethinking Latent Interface in Multi-Agent Systems](https://arxiv.org/abs/2611.31582)**<br>
  `2026-11-23` · arXiv<br>
  With the same upstream role prompts, the authors often match or improve on LatentMAS after removing latent inputs. They also test alignment and rollout length.

- **[Safety of Latent Communication in Multi-Agent Systems](https://arxiv.org/abs/2609.39788)**<br>
  `2026-09-30` · arXiv · [Code](https://github.com/moosec-lab/Latent-Safety)<br>
  Across three agent topologies, training only the communication links on benign data increased compliance with harmful requests compared with text communication.

- **[Beyond the Transcript: Detecting Covert Coordination in Latent Multi-Agent Communication](https://arxiv.org/abs/2608.19161)**<br>
  `2026-08-19` · arXiv<br>
  **VLA** links private messages to public bids in controlled auctions. It compares delivered, blocked and replaced messages to measure their effect on bidding.

- **[When Does Latent Communication Pay? A Causal Audit of Relayed KV Caches in Multi-Agent LLMs](https://arxiv.org/abs/2608.04893)**<br>
  `2026-08-05` · arXiv<br>
  Swapping caches across examples has a much larger effect on LatentMAS when the sender alone holds key evidence. The study also tests C2C and Shi et al.’s KVComm.

- **[Do Latent Channels Actually Communicate? A Causal Audit of Latent Multi-Agent LLM Communication](https://arxiv.org/abs/2607.26773)**<br>
  `2026-07-29` · arXiv<br>
  The authors replace the message with one from a different example or one the receiver generates itself. These controls separate the value of matching content from the value of another agent.

## Resources

### Tutorials and Surveys

- [Towards the Science of Multi-Agent Communication](https://xuanwang91.github.io/2026-12-09-neurips26-tutorial) — NeurIPS 2026 tutorial by Yi Fang, Yu Zhang and Xuan Wang.<br>
  [LLM communication slides](https://drive.google.com/file/d/1rcw8jFUIaOKcPWW3lyWuDMXcc_okPjTK/view?usp=sharing) · [Evaluation and reliability slides](https://drive.google.com/file/d/1y-KkBViQy0v4zzi-3-toD_D-N7n_Vkcw/view?usp=sharing) · [Companion survey](https://yifang99.github.io/Towards-The-Science-of-Agent-Communication/)

### Related Lists

- [Awesome Latent Space](https://github.com/xlyu0106/Awesome-Latent-Space) — Latent reasoning and communication.
- [Awesome Latent CoT](https://github.com/EIT-NLP/Awesome-Latent-CoT) — Continuous and latent chain-of-thought methods.
- [Awesome LLM](https://github.com/Hannibal046/Awesome-LLM) — General LLM research.

## Contributing

[Suggest a paper](https://github.com/baiyimeng/awesome-latent-mas/issues/new?template=suggest-paper.yml), [report a correction](https://github.com/baiyimeng/awesome-latent-mas/issues/new?template=report-correction.yml) or open a pull request. See the [selection and classification guide](CONTRIBUTING.md).

Original summaries and diagram are available under [CC0](LICENSE). Linked works retain their own licenses.
