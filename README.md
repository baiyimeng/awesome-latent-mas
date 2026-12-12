# Awesome Latent Multi-Agent Systems [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

Research on **latent reasoning and state-based communication in LLM/VLM multi-agent systems**, organized by where the message state comes from.

[![Papers](https://img.shields.io/badge/papers-44-2563eb)](#papers) [![Last commit](https://img.shields.io/github/last-commit/baiyimeng/awesome-latent-mas/main)](https://github.com/baiyimeng/awesome-latent-mas/commits/main/)

**Contents:** [Taxonomy](#taxonomy) · [Quick Index](#quick-index) · [Papers](#papers) · [Tutorials and Surveys](#tutorials-and-surveys) · [Related Lists](#related-lists) · [Editorial Policy](#editorial-policy) · [Contributing](#contributing)  
**Paper sections:** [Context](#context-encoding-state-transfer) · [Text](#text-generation-state-transfer) · [Direct](#direct-latent-message-generation) · [Analysis and Safety](#analysis-and-safety)

## Taxonomy

![Three inference-time communication paths: context encoding, text generation, and direct latent-message generation.](assets/communication-paths.svg)

| Category | Where do the transmitted states come from? | Representative comparison |
| :--- | :--- | :--- |
| **Context-Encoding State Transfer** | Processing already available inputs, such as documents, observations or shared context. | C2C transfers prompt-derived KV. |
| **Text-Generation State Transfer** | A discrete generation process that produces a plan, reply or other token trajectory. | Agent Primitives transfers KV over generated tokens. |
| **Direct Latent-Message Generation** | Newly generated continuous positions or dedicated latent message blocks, without first generating the corresponding text. | LatentMAS transfers KV accumulated during latent rollout. |

## Quick Index

<details>
<summary>Compare papers by carrier, model compatibility, training and code</summary>

Paths: **Context** (context encoding), **Text** (text generation), **Direct** (direct latent generation), and **Analysis** (analysis & safety). **Variant** indicates variant-dependent behavior; **—** marks unspecified or not applicable fields.

<!-- paper-index:start -->
| Paper | Path | Carrier | Heterogeneous? | Training-free? | Code |
| :--- | :--- | :--- | :---: | :---: | :--- |
| [Thinking is Talking](https://arxiv.org/abs/2612.16395) | Context | Recurrent hidden states | No | Yes | — |
| [Universal Neuralese](https://arxiv.org/abs/2612.08683) | Context | Hidden states → KV (+ copied text) | Yes | No | [Code](https://github.com/Ayan-Bandyopadhyay/neuralese-swarms) |
| [PreLat](https://arxiv.org/abs/2612.02983) | Context | Hidden states → input embeddings | Yes | No | — |
| [Latent-Lens](https://arxiv.org/abs/2610.41751) | Context | Hidden states → input embeddings | Yes | No | — |
| [CacheBack](https://arxiv.org/abs/2609.32046) | Context | KV + text request | — | Yes | [Code](https://github.com/agentcacheback/cacheback) |
| [XKV](https://arxiv.org/abs/2608.20617) | Context | KV | Yes | No | — |
| [XBridge](https://arxiv.org/abs/2608.11676) | Context | Hidden states + lexical anchors | Yes | No | [Code](https://github.com/WooseongYang/XBridge) |
| [Dense Latent Communication](https://arxiv.org/abs/2606.13594) | Context | KV | Yes | No | — |
| [LCF / LCF-X](https://arxiv.org/abs/2605.22863) | Context | KV | Yes | No | — |
| [LRAgent](https://arxiv.org/abs/2602.01053) | Context | KV reuse | No | — | [Code](https://github.com/hjeon2k/LRAgent) |
| [Q-KVComm](https://arxiv.org/abs/2512.17914) | Context | KV + text | — | Yes | — |
| [KVCOMM (Ye et al.)](https://arxiv.org/abs/2510.12872) | Context | KV reuse | — | Yes | [Code](https://github.com/FastMAS/KVCOMM) |
| [C2C](https://arxiv.org/abs/2510.03215) | Context | KV | Yes | No | [Code](https://github.com/thu-nics/C2C) |
| [KVComm (Shi et al.)](https://arxiv.org/abs/2510.03346) | Context | KV | No | Yes | [Code](https://github.com/Zephyroam/KVComm) |
| [AC](https://arxiv.org/abs/2501.14082) | Context | Activation | — | Variant | — |
| [DroidSpeak](https://arxiv.org/abs/2411.02820) | Context | KV reuse | No | — | — |
| [StateBridge](https://arxiv.org/abs/2608.13317) | Text | Hidden states → input embeddings | No | Yes | [Code](https://github.com/YanwenPneg/StateBridge) |
| [KV-PRM](https://arxiv.org/abs/2607.09153) | Text | KV | Variant | No | [Code](https://github.com/KrumperIsOK/KV-PRM) |
| [CondenseFlow](https://aclanthology.org/2026.findings-acl.669/) | Text | KV compression | — | No | [Code](https://github.com/xxy33/condenseflow) |
| [Parallel-Synthesis](https://arxiv.org/abs/2606.14672) | Text | KV | No | No | [Weights](https://huggingface.co/Graph-COM/Parallel-Synthesis-qwen3-14B) |
| [Latent-DARM](https://arxiv.org/abs/2603.09184) | Text | Hidden states → input embeddings | Yes | No | — |
| [RelayCaching](https://arxiv.org/abs/2603.13289) | Text | KV reuse | — | Yes | [Code](https://github.com/YingshengGeng/RelayCaching) |
| [Agent Primitives](https://arxiv.org/abs/2602.03695) | Text | KV | No | Yes | [Reference](https://github.com/haibojin001/AgentPrimitives) |
| [Interlat](https://arxiv.org/abs/2511.09149) | Text | Hidden states → input embeddings | — | No | [Code](https://github.com/XiaoDu-flying/Interlat) |
| [ThoughtComm](https://arxiv.org/abs/2510.20733) | Text | Structured latents + text | — | No | [Unofficial](https://github.com/AUMEZAK/thoughtcomm) |
| [SDE](https://arxiv.org/abs/2506.19209) | Text | Hidden-state deltas + text | No | Yes | [Code](https://github.com/LittleDinoC/StateDelta) |
| [SelectKV / HyLaMAS](https://arxiv.org/abs/2610.37779) | Direct | KV / recurrent and convolution states | No | Yes | [SelectKV code](https://github.com/mliao2710/SelectKV) / [HyLaMAS code](https://github.com/aaron-sz/HyLaMAS) |
| [Thought Blocks](https://arxiv.org/abs/2610.23056) | Direct | KV blocks | — | No | — |
| [KITE](https://arxiv.org/abs/2610.08820) | Direct | Key-layer KV | — | Yes | — |
| [LaMAR](https://doi.org/10.1145/3832783.3837423) | Direct | KV + text bridge | No | — | — |
| [LatentDx](https://arxiv.org/abs/2606.13945) | Direct | KV / input embeddings | Variant | No | [Code](https://github.com/AlexandreWANG915/LatentDx) |
| [HyLaT](https://arxiv.org/abs/2605.25421) | Direct | Latent embeddings + text | Variant | No | [Code](https://github.com/xymou/hylat) |
| [RecursiveMAS](https://arxiv.org/abs/2604.25917) | Direct | Hidden states → input embeddings | Yes | No | [Code](https://github.com/RecursiveMAS/RecursiveMAS) |
| [DiffMAS](https://arxiv.org/abs/2604.21794) | Direct | Latent KV trace | — | No | — |
| [Less Latent / OBF](https://arxiv.org/abs/2604.13349) | Direct | KV compression | — | Yes | [Code](https://github.com/markli404/When-Less-Latent-Leads-to-Better-Relay) |
| [Vision Wormhole](https://arxiv.org/abs/2602.15382) | Direct | Latent → image-token inputs | Yes | No | — |
| [LatentMAS](https://arxiv.org/abs/2511.20639) | Direct | KV / input embeddings | No | Yes | [Code](https://github.com/Gen-Verse/LatentMAS) |
| [CIPHER](https://arxiv.org/abs/2310.06272) | Direct | Soft embeddings | — | Yes | [Unofficial](https://github.com/chaudatascience/cipher_multiagent_debate) |
| [Chasm](https://arxiv.org/abs/2611.34278) | Analysis | KV | Yes | No | — |
| [LatentLens](https://arxiv.org/abs/2611.31582) | Analysis | — | — | — | — |
| [Safety of Latent Communication](https://arxiv.org/abs/2609.39788) | Analysis | Latent link | — | No | — |
| [Beyond the Transcript / VLA](https://arxiv.org/abs/2608.19161) | Analysis | — | — | — | — |
| [When Does Latent Communication Pay?](https://arxiv.org/abs/2608.04893) | Analysis | KV | — | — | — |
| [Do Latent Channels Actually Communicate?](https://arxiv.org/abs/2607.26773) | Analysis | — | — | — | — |
<!-- paper-index:end -->

</details>

## Papers

Communication methods are grouped by how the transmitted states are produced at inference time, followed by analysis and safety studies.

### Context-Encoding State Transfer

The sender exposes representations formed while processing available context. This includes semantic transfer and shared-context computation reuse; neither requires a new intermediate reasoning message.

- **[Thinking is Talking: Looped Transformers Natively Support Latent Communication](https://arxiv.org/abs/2612.16395)** — **Thinking is Talking**.<br>
  `2026-12-10` · arXiv.<br>
  Transplants recurrent hidden states from original prompt positions between instances of the same frozen model. A separate variant transfers states from generated reasoning.<br>
  <sub>Recurrent hidden states · Same model · Training-free</sub>

- **[Universal Neuralese: Cross-Family KV-Cache Communication for Multi-Agent LLM Swarms](https://arxiv.org/abs/2612.08683)** — **Universal Neuralese**.<br>
  `2026-12-05` · arXiv · [Code](https://github.com/Ayan-Bandyopadhyay/neuralese-swarms).<br>
  Pools document prefill states and translates them into receiver KV. Fitted rotations let new sender families reuse a trained anchor translator; a hybrid variant prepends up to 16 copied words.<br>
  <sub>Hidden states → KV · Heterogeneous models · Trained anchor interface</sub>

- **[PreLat: Prefill States as Latent Messages Between Model Families](https://arxiv.org/abs/2612.02983)** — **PreLat**.<br>
  `2026-12-02` · arXiv.<br>
  Compresses the sender’s question-conditioned prefill states into latent slots and maps them to soft input embeddings for a frozen receiver from another model family, without decoding a text message.<br>
  <sub>Hidden states → input embeddings · Heterogeneous models · Trained interface</sub>

- **[Latent-Lens: Visual Perception in Small Language Models Through Latent Communication](https://arxiv.org/abs/2610.41751)** — **Latent-Lens**.<br>
  `2026-10-30` · [NeurIPS 2026](https://www.microsoft.com/en-us/research/publication/latent-lens-visual-perception-in-small-language-models-through-latent-communication/).<br>
  A vision-language sender pools hidden states across three depth bands while encoding an image and question. A learned projector supplies them as soft prefixes to a text-only receiver with attention LoRA.<br>
  <sub>Hidden states → input embeddings · Heterogeneous VLM/SLM · Trained interface</sub>

- **[Receiver-Conditioned Latent Communication gives 94% CacheBack](https://arxiv.org/abs/2609.32046)** — **CacheBack**.<br>
  `2026-09-25` · arXiv · [Code](https://github.com/agentcacheback/cacheback).<br>
  Uses a receiver’s information request to select useful positions from a sender’s existing context cache; the request and returned KV travel in opposite directions.<br>
  <sub>KV + text request · Training-free</sub>

- **[Dual-Cache Latent Space Communication between Heterogeneous Language Models](https://arxiv.org/abs/2608.20617)** — **XKV**.<br>
  `2026-08-20` · arXiv.<br>
  Conditions a translator on both agents’ context caches, then writes position-specific residuals into the receiver’s native KV representation.<br>
  <sub>KV · Heterogeneous models · Trained interface</sub>

- **[XBridge: Entity-Grounded Latent Bridge for Heterogeneous LLM Communication](https://arxiv.org/abs/2608.11676)** — **XBridge**.<br>
  `2026-08-12` · NeurIPS 2026 · [Code](https://github.com/WooseongYang/XBridge).<br>
  Maps the original context into receiver-vocabulary anchors and lets the receiver query the sender’s context hidden states through trained gated cross-attention.<br>
  <sub>Hidden states + lexical anchors · Heterogeneous models · Trained bridge</sub>

- **[See What I See, Know What I Think: Dense Latent Communication Across Heterogeneous Agents](https://arxiv.org/abs/2606.13594)** — **Dense Latent Communication**.<br>
  `2026-06-11` · arXiv.<br>
  Aligns dense input-derived KV caches across agents and evaluates shared, missing and complementary receiver context, including a two-sender setting.<br>
  <sub>KV · Heterogeneous models · Trained interface</sub>

- **[Latent Cache Flow: Model-to-Model Communication Without Text](https://arxiv.org/abs/2605.22863)** — **LCF / LCF-X**.<br>
  `2026-05-19` · [ICML 2026 AdaptFM Workshop](https://openreview.net/pdf/ad6e6d97d3d8d92825fa0d2d26b8e6caea4bcd64.pdf).<br>
  Compresses and jointly translates keys and values; LCF-X pools the sender’s private context into summaries that do not require token-aligned receiver inputs.<br>
  <sub>KV · Heterogeneous models · Trained interface</sub>

- **[LRAgent: Efficient KV Cache Sharing for Multi-LoRA LLM Agents](https://arxiv.org/abs/2602.01053)** — **LRAgent**.<br>
  `2026-02-01` · [ICML 2026](https://hjeon2k.github.io/hyesungjeon.github.io/) · [Code](https://github.com/hjeon2k/LRAgent).<br>
  Separates reusable base-model caches from agent-specific low-rank contributions, with Flash-LoRA-Attention to reconstruct adapter effects efficiently.<br>
  <sub>KV reuse · Shared base with LoRA agents</sub>

- **[Q-KVComm: Efficient Multi-Agent Communication Via Adaptive KV Cache Compression](https://arxiv.org/abs/2512.17914)** — **Q-KVComm**.<br>
  `2025-11-27` · arXiv.<br>
  Compresses context-derived KV through layer selection, adaptive quantization and statistical calibration, retaining an explicit channel for extracted key facts.<br>
  <sub>KV + text · Training-free</sub>

- **[KVCOMM: Online Cross-context KV-cache Communication for Efficient LLM-based Multi-agent Systems](https://arxiv.org/abs/2510.12872)** — **KVCOMM (Ye et al.)**.<br>
  `2025-10-14` · NeurIPS 2025 · [Code](https://github.com/FastMAS/KVCOMM).<br>
  Reuses KV for overlapping text contexts under different agent prefixes, estimating cache corrections from an online anchor pool. Its focus is avoiding repeated prefill; Shi et al.’s similarly named KVComm instead selects layers for semantic communication.<br>
  <sub>KV reuse · Training-free</sub>

- **[Cache-to-Cache: Direct Semantic Communication Between Large Language Models](https://arxiv.org/abs/2510.03215)** — **C2C**.<br>
  `2025-10-03` · ICLR 2026 · [Code](https://github.com/thu-nics/C2C).<br>
  Projects and fuses prompt-derived KV caches across models; the main interface uses aligned inputs, with an agentic-flow extension.<br>
  <sub>KV · Heterogeneous models · Trained interface</sub>

- **[KVComm: Enabling Efficient LLM Communication through Selective KV Sharing](https://arxiv.org/abs/2510.03346)** — **KVComm (Shi et al.)**.<br>
  `2025-10-02` · ICLR 2026 · [Code](https://github.com/Zephyroam/KVComm).<br>
  Selects informative layers of the sender’s context-prefill KV cache for receiver attention; the sender need not generate an intermediate answer.<br>
  <sub>KV · Same model / same-base fine-tunes · Training-free</sub>

- **[Communicating Activations Between Language Model Agents](https://arxiv.org/abs/2501.14082)** — **AC**.<br>
  `2025-01-23` · ICML 2025.<br>
  Transfers an intermediate activation from one model into another during a forward pass, using direct fusion or an optional learned linear map.<br>
  <sub>Activation · Optional alignment training</sub>

- **[DroidSpeak: KV Cache Sharing for Cross-LLM Communication and Multi-LLM Serving](https://arxiv.org/abs/2411.02820)** — **DroidSpeak**.<br>
  `2024-11-05` · [NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/liu-yuhan).<br>
  Reuses shared-context KV across model variants with selective layer recomputation; its MetaGPT evaluation demonstrates reuse in a coder–tester workflow. Published as *DroidSpeak: KV Cache Sharing Across Fine-tuned Model Variants*.<br>
  <sub>KV reuse · Same architecture, different weights</sub>

### Text-Generation State Transfer

The sender follows a discrete generation process, while another agent consumes states from that trajectory—including hidden-state messages, state-delta side channels, decoding-to-prefill KV reuse, and discrete diffusion planning.

- **[StateBridge: Training-free Hidden-state Alignment for Latent Communication in LLM Multi-Agent Systems](https://arxiv.org/abs/2608.13317)** — **StateBridge**.<br>
  `2026-08-13` · COLM 2026 · [Code](https://github.com/YanwenPneg/StateBridge).<br>
  Aligns hidden states accompanying a sender’s decoded tokens into a receiver-compatible soft prefix using closed-form geometry and norm calibration.<br>
  <sub>Hidden → input embeddings · Same model · Training-free</sub>

- **[KV-PRM: Efficient Process Reward Modeling via KV-Cache Transfer for Multi-Agent Test-Time Scaling](https://arxiv.org/abs/2607.09153)** — **KV-PRM**.<br>
  `2026-07-10` · NeurIPS 2026 · [Code](https://github.com/KrumperIsOK/KV-PRM).<br>
  Scores a generator’s decoded reasoning trajectory from its existing KV cache with one verify token and a trained LoRA verifier, with a separately trained adapter for cross-architecture cache mapping.<br>
  <sub>KV · Trained verifier · Cross-architecture adapter</sub>

- **[CondenseFlow: Scalable Latent Space Collaboration via Semantic Compression for Multi-Agent Systems](https://aclanthology.org/2026.findings-acl.669/)** — **CondenseFlow**.<br>
  `2026-07 (proceedings)` · [ACL 2026 Findings](https://aclanthology.org/2026.findings-acl.669/) · [Code](https://github.com/xxy33/condenseflow).<br>
  Compresses inter-agent KV caches with learnable semantic probes. The [released generation wrapper](https://github.com/xxy33/condenseflow/blob/main/src/models/ltc_wrapper.py#L105-L127) produces discrete tokens before cache compression, so its communicated states follow a text-generation trajectory.<br>
  <sub>KV compression · Trained probes</sub>

- **[Towards Direct Latent-Space Synthesis for Parallel Branches in LLM-Agent Workflows](https://arxiv.org/abs/2606.14672)** — **Parallel-Synthesis**.<br>
  `2026-06-12` · NeurIPS 2026 · [Weights](https://huggingface.co/Graph-COM/Parallel-Synthesis-qwen3-14B).<br>
  Transfers the KV caches of independently generated worker outputs to a synthesizer after positional re-encoding and learned cache mapping. The synthesizer uses a jointly trained LoRA adapter.<br>
  <sub>KV · Same backbone · Trained mapper and synthesizer adapter</sub>

- **[Latent-DARM: Bridging Discrete Diffusion And Autoregressive Models For Reasoning](https://arxiv.org/abs/2603.09184)** — **Latent-DARM**.<br>
  `2026-03-10` · ICLR 2026 LIT Workshop.<br>
  Passes the final hidden states of a discrete-diffusion planner to an autoregressive executor. These states arise from plan generation via denoising, rather than a continuous autoregressive latent loop.<br>
  <sub>Hidden → input embeddings · Heterogeneous models · Trained projector</sub>

- **[RelayCaching: Accelerating LLM Collaboration via Decoding KV Cache Reuse](https://arxiv.org/abs/2603.13289)** — **RelayCaching**.<br>
  `2026-02-28` · [ICML 2026](https://icml.cc/Downloads/2026) · [Code](https://github.com/YingshengGeng/RelayCaching).<br>
  Reuses KV created during an upstream agent’s text decoding in the next agent’s prefill, selectively correcting prefix-dependent discrepancies.<br>
  <sub>KV reuse · Training-free</sub>

- **[Agent Primitives: Reusable Latent Building Blocks for Multi-Agent Systems](https://arxiv.org/abs/2602.03695)** — **Agent Primitives**.<br>
  `2026-02-03` · [ICML 2026](https://dream.ischool.illinois.edu/blogs/agent_primitives.html) · [Reference implementation](https://github.com/haibojin001/AgentPrimitives).<br>
  Builds reusable review, voting and planning operators around KV transfer, passing caches over the prompt and autoregressively generated token sequence.<br>
  <sub>KV · Same model · Training-free</sub>

- **[Enabling Agents to Communicate Entirely in Latent Space](https://arxiv.org/abs/2511.09149)** — **Interlat**.<br>
  `2025-11-12` · ACL 2026 · [Code](https://github.com/XiaoDu-flying/Interlat).<br>
  Passes plan-generation hidden states to an actor through a trained adapter; its compressed variant instead generates a short continuous latent message directly.<br>
  <sub>Hidden → input embeddings · Trained interface / models</sub>

- **[Thought Communication in Multiagent Collaboration](https://arxiv.org/abs/2510.20733)** — **ThoughtComm**.<br>
  `2025-10-23` · NeurIPS 2025 Spotlight · [Unofficial implementation](https://github.com/AUMEZAK/thoughtcomm).<br>
  Extracts shared and private latent factors from agents’ response states with a sparsity-regularized autoencoder, then injects structured thoughts through prefix adaptation during debate.<br>
  <sub>Structured latents + text · Trained interface</sub>

- **[Augmenting Multi-Agent Communication with State Delta Trajectory](https://arxiv.org/abs/2506.19209)** — **SDE**.<br>
  `2025-06-24` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.518/) · [Code](https://github.com/LittleDinoC/StateDelta).<br>
  Augments a generated text message with token-wise hidden-state changes, exposing information from the sender’s discrete decoding trajectory.<br>
  <sub>Hidden-state deltas + text · Same model · Training-free</sub>

### Direct Latent-Message Generation

The sender constructs new continuous messages instead of first producing their discrete textual counterparts. This includes autoregressive hidden-state or soft-embedding rollout, compression of such trajectories, and parallel continuation-state writers.

- **[Selective and Hybrid-State Communication for Latent Multi-Agent Systems](https://arxiv.org/abs/2610.37779)** — **SelectKV / HyLaMAS**.<br>
  `2026-10-27` · [NeurIPS 2026 Resource-Aware Agentic AI Workshop](https://resource-aware-workshop.github.io/) · [SelectKV code](https://github.com/mliao2710/SelectKV) · [HyLaMAS code](https://github.com/aaron-sz/HyLaMAS).<br>
  SelectKV preserves inherited cache positions while pruning KV from newly generated latent steps. HyLaMAS transfers attention KV along with the recurrent and convolution states of Gated DeltaNet layers between agents.<br>
  <sub>KV / recurrent and convolution states · Continuous latent steps</sub>

- **[Thought Blocks: Non-Autoregressive Latent Communication for Multi-Agent Systems via Trajectory-to-State Compilation](https://arxiv.org/abs/2610.23056)** — **Thought Blocks**.<br>
  `2026-10-16` · arXiv.<br>
  Distills a latent-rollout teacher into a writer that constructs continuation KV blocks in one shot, replacing sequential message generation at inference.<br>
  <sub>KV blocks · Trained writer · Parallel generation</sub>

- **[Task-Oriented Key-Layer KV Communication for Efficient Latent Multi-Agent Collaboration](https://arxiv.org/abs/2610.08820)** — **KITE**.<br>
  `2026-09-24` · arXiv.<br>
  Selects a task-relevant layer of latent KV continuation state using receiver trajectory distortion, reducing the state needed for downstream latent collaboration.<br>
  <sub>Key-layer KV · Training-free</sub>

- **[LaMAR: Latent Multi-agent Collaboration via KV-Cache Communication for Automated Program Repair](https://doi.org/10.1145/3832783.3837423)** — **LaMAR**.<br>
  `2026-06-18 (accepted)` · [ASE 2026 Research Papers](https://conf.researchr.org/details/ase-2026/ase-2026-research-track/127/LaMAR-Latent-Multi-agent-Collaboration-via-KV-Cache-Communication-for-Automated-Prog).<br>
  Generates continuous latent states through hidden-state feedback and transfers the resulting KV within bug-analysis and repair chains, using a text bridge by default or direct KV transfer.<br>
  <sub>KV + text bridge · Same model · Continuous latent steps</sub>

- **[LatentDx: Latent Multi-Agent Communication for Cross-Hospital Rare-Disease Diagnosis](https://arxiv.org/abs/2606.13945)** — **LatentDx**.<br>
  `2026-06-11` · arXiv · [Code](https://github.com/AlexandreWANG915/LatentDx).<br>
  Hospital agents generate compact latent blocks from local evidence and send them to a host; LatentDx-H uses same-backbone KV blocks and LatentDx-X aligns states across model families.<br>
  <sub>KV / input embeddings · Trained interfaces</sub>

- **[HyLaT: Efficient Multi-Agent Communication via Hybrid Latent-Text Protocol](https://arxiv.org/abs/2605.25421)** — **HyLaT**.<br>
  `2026-05-25` · arXiv · [Code](https://github.com/xymou/hylat).<br>
  Trains agents to generate and exchange an autoregressive latent segment followed by a concise textual output over multiple interaction rounds.<br>
  <sub>Latent embeddings + text · LoRA / SFT</sub>

- **[Recursive Multi-Agent Systems](https://arxiv.org/abs/2604.25917)** — **RecursiveMAS**.<br>
  `2026-04-28` · [NeurIPS 2026](https://recursivemas.github.io/) · [Code](https://github.com/RecursiveMAS/RecursiveMAS).<br>
  Uses inner links for continuous latent reasoning and outer links for cross-agent transfer, feeding the last agent’s state back to the first for recursive collaboration.<br>
  <sub>Hidden → input embeddings · Heterogeneous models · Trained links</sub>

- **[Learning to Communicate: Toward End-to-End Optimization of Multi-Agent Language Systems](https://arxiv.org/abs/2604.21794)** — **DiffMAS**.<br>
  `2026-04-23` · arXiv.<br>
  Uses supervised LoRA adaptation to optimize the encoding and consumption of sequential multi-agent latent KV traces.<br>
  <sub>Latent KV trace · LoRA / SFT</sub>

- **[When Less Latent Leads to Better Relay: Information-Preserving Compression for Latent Multi-Agent LLM Collaboration](https://arxiv.org/abs/2604.13349)** — **Less Latent / OBF**.<br>
  `2026-04-14` · arXiv · [Code](https://github.com/markli404/When-Less-Latent-Leads-to-Better-Relay).<br>
  Prunes LatentMAS-style KV messages and folds discarded low-rank orthogonal residual information back into retained states.<br>
  <sub>KV compression · Training-free</sub>

- **[Vision Wormhole: Latent-Space Communication in Heterogeneous Multi-Agent Systems](https://arxiv.org/abs/2602.15382)** — **Vision Wormhole**.<br>
  `2026-02-17` · arXiv.<br>
  Compresses a sender’s latent rollout through a shared reference space and decodes it into a receiving VLM’s image-token interface.<br>
  <sub>Latent → image-token inputs · Heterogeneous models · Trained codec</sub>

- **[Latent Collaboration in Multi-Agent Systems](https://arxiv.org/abs/2511.20639)** — **LatentMAS**.<br>
  `2025-11-25` · ICML 2026 Spotlight · [Code](https://github.com/Gen-Verse/LatentMAS).<br>
  Generates latent thoughts by feeding aligned hidden states back as inputs, then transfers the resulting layer-wise KV across agents. The cache contains both prompt states and newly generated latent states.<br>
  <sub>KV / input embeddings · Same model · Training-free</sub>

- **[Let Models Speak Ciphers: Multiagent Debate through Embeddings](https://arxiv.org/abs/2310.06272)** — **CIPHER**.<br>
  `2023-10-10` · ICLR 2024 · [Unofficial implementation](https://github.com/chaudatascience/cipher_multiagent_debate).<br>
  Replaces single-token sampling with probability-weighted embeddings, feeding the continuous vectors back into generation and exchanging them during multi-agent debate.<br>
  <sub>Soft embeddings · Training-free</sub>

### Analysis and Safety

Audits, interpretability and safety studies of latent multi-agent interaction.

- **[Latent-in-the-Middle: On the Security of Cross-Model Latent Communication in Multi-Agent Systems](https://arxiv.org/abs/2611.34278)** — **Chasm**.<br>
  `2026-11-25` · arXiv.<br>
  Evaluates how learned cross-model KV translation affects receiver safety and tests a receiver-side guard on transferred caches.<br>
  <sub>Interface safety · Heterogeneous models</sub>

- **[LatentLens: Rethinking Latent Interface in Multi-Agent Systems](https://arxiv.org/abs/2611.31582)** — **LatentLens**.<br>
  `2026-11-23` · arXiv.<br>
  Holds the agent scaffold fixed to isolate the effect of LatentMAS rollouts, then tests how state realignment and rollout length affect accuracy.<br>
  <sub>Scaffold control · Interface analysis</sub>

- **[Safety of Latent Communication in Multi-Agent Systems](https://arxiv.org/abs/2609.39788)** — **Safety of Latent Communication**.<br>
  `2026-09-30` · arXiv.<br>
  Studies how trainable latent links affect frozen agents’ safety, including link-level attacks, optimization and repair.<br>
  <sub>Interface safety</sub>

- **[Beyond the Transcript: Detecting Covert Coordination in Latent Multi-Agent Communication](https://arxiv.org/abs/2608.19161)** — **Beyond the Transcript / VLA**.<br>
  `2026-08-19` · arXiv.<br>
  Combines activation monitoring, counterfactual influence analysis and sparse-autoencoder interpretation to detect covert coordination in a controlled multi-agent auction setting.<br>
  <sub>Monitoring and intervention</sub>

- **[When Does Latent Communication Pay? A Causal Audit of Relayed KV Caches in Multi-Agent LLMs](https://arxiv.org/abs/2608.04893)** — **When Does Latent Communication Pay?**.<br>
  `2026-08-05` · arXiv.<br>
  Audits relayed KV using mismatched, zero and random caches, testing whether gains depend on sender information unavailable to the receiver.<br>
  <sub>Causal audit</sub>

- **[Do Latent Channels Actually Communicate? A Causal Audit of Latent Multi-Agent LLM Communication](https://arxiv.org/abs/2607.26773)** — **Do Latent Channels Actually Communicate?**.<br>
  `2026-07-29` · arXiv.<br>
  Uses controlled message substitutions to separate the effect of receiving a message, its example-specific content, and the contribution of another agent.<br>
  <sub>Causal audit</sub>

## Tutorials and Surveys

- **[Towards The Science of Multi-Agent Communication](https://xuanwang91.github.io/2026-12-09-neurips26-tutorial)**.<br>
  `2026-12-09` · NeurIPS 2026 tutorial · Yi Fang, Yu Zhang and Xuan Wang.<br>
  Separates communication format from message content and compares channels by bandwidth, computational cost, robustness, generalization and interpretability.<br>
  [LLM communication slides](https://drive.google.com/file/d/1rcw8jFUIaOKcPWW3lyWuDMXcc_okPjTK/view?usp=sharing) · [Evaluation and reliability slides](https://drive.google.com/file/d/1y-KkBViQy0v4zzi-3-toD_D-N7n_Vkcw/view?usp=sharing) · [Companion survey](https://yifang99.github.io/Towards-The-Science-of-Agent-Communication/)

## Related Lists

- [Awesome Latent Space](https://github.com/xlyu0106/Awesome-Latent-Space) — Broader research on latent-space reasoning and communication.
- [Awesome Latent CoT](https://github.com/EIT-NLP/Awesome-Latent-CoT) — Continuous and latent chain-of-thought research, including single-agent methods outside this list's scope.
- [Awesome LLM](https://github.com/Hannibal046/Awesome-LLM) — General LLM papers and resources.

## Editorial Policy

<details>
<summary>Scope, classification rules &amp; reading the list</summary>

### Scope

This list covers **latent reasoning and state-based communication in LLM/VLM multi-agent systems**: agent-local continuous reasoning, cross-agent exchange of embeddings, activations and KV caches, and cross-agent state reuse. It also includes analysis, safety research and applications of these mechanisms.

Systems may use shared or heterogeneous models, two or more collaborating agents, and one-way or multi-round interaction. Agent-local latent reasoning can coexist with textual communication, and inter-agent messages may combine latent states with text.

### Classification rules

**All three can use KV.** KV is a carrier, not evidence that an agent performed continuous latent reasoning. Likewise, input embeddings can carry either text-derived hidden states or directly generated latents.

- **Classify inference, not supervision.** Text used to train a latent sender does not make its inference-time messages text-generated.
- **Separate variants.** Interlat's base protocol and compressed sender follow different paths. A mixed cache can contain prompt, text and latent positions; its entry identifies the distinguishing mechanism.
- **Keep independent attributes separate.** Carrier, accompanying text, model compatibility and training are properties of a method, not competing categories. “Hybrid” refers to the inter-agent message, not merely textual questions and final answers.
- **Reuse follows its source.** Generic shared-context caching is listed under context encoding; reuse specifically of an upstream decoding trajectory is listed under text generation. Context reuse can also apply to earlier agents' textual messages.
- **Compression preserves provenance.** Pooling or quantizing an existing cache does not by itself turn context encoding into direct latent generation. A writer trained to synthesize new continuation states, such as Thought Blocks, is listed under direct generation.

### Reading the List

Entries are sorted newest-first within each category by **arXiv v1 submission date** (or acceptance/proceedings date for non-arXiv papers). Venues are shown once accepted; otherwise `arXiv` is listed. Official code links are preferred, and unofficial or reference implementations are labeled explicitly.

</details>

## Contributing

Suggestions and corrections are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md), then [suggest a paper](https://github.com/baiyimeng/awesome-latent-mas/issues/new?template=suggest-paper.yml) or open a pull request. Explain **which agents collaborate** and **how the communicated state is produced**, with a pointer to the method or implementation.

The original descriptions and overview diagram are released under [CC0](LICENSE). Linked papers and implementations retain their respective licenses.
