---
title: "World Models: Computing the Uncomputable"
source: "Not Boring"
date: 2026-03-19
topic: ml-fundamentals
tags: [world-models, reinforcement-learning, robotics, diffusion-models, self-supervised-learning, ai-funding]
link: "https://www.notboring.co/p/world-models"
gmail_thread: "19d062c62bbc1224"
---

## Summary

A long essay by Packy McCormick co-written with Pim DeWitte (CEO of General Intuition, the Medal spin-out) that explains what World Models are, how they are built, their eight-year modern history and the current field. A World Model is an action-conditioned predictor: where a video model learns P(next frame | frame), a World Model learns P(next state | state, action), so an agent can act inside it and see the world respond. The essay walks through the waves from Schmidhuber's 1990 RNN and Sutton's Dyna to Ha and Schmidhuber's 2018 "World Models", Dreamer, MuZero, IRIS, DIAMOND, GAIA, Genie and V-JEPA 2, then maps the players (World Labs, AMI Labs, DeepMind, Wayve, Decart, Runway, Physical Intelligence, Moonlake) and ends with General Intuition's bet on action-labelled gaming clips.

## Key takeaways

- A World Model turns simulation cost into a fixed cost: one neural network forward pass, whatever the scene's complexity, because the dynamics (crowds, physics) were absorbed in training, while a hand-coded engine scales with the number of agents and interactions (O(N) to O(N^2)).
- Actions are the compressing signal: they carry the information needed to unroll the next states, which is why action-labelled data (ground truth, not inferred) is the main bottleneck for every approach.
- Training data is (before, action, after); models predict in a learned latent space to save compute; naive MSE prediction gives blurry averages of possible futures, which diffusion (commits to one mode), autoregressive tokens (consistent sampling) and JEPA (never decodes pixels) each handle differently.
- Two schools: generative World Models (DIAMOND, GAIA-2, Genie 3) produce visible, playable futures that humans can inspect and debug; latent World Models (MuZero, JEPA, Dreamer) plan in abstract space, which is faster but harder to evaluate, slower to iterate on and prone to representation collapse.
- World Model versus policy: the model is the dream, the policy is the dreamer; recent work starts a policy from a World Model's weights and trains it to predict actions instead of frames.
- Video models (Sora, Veo) are not World Models because you cannot act in them; VLAs (RT-2, Physical Intelligence's pi models) are the pragmatic path that reuses LLM infrastructure but needs lots of real robot data and generalises poorly out of distribution.
- Generalisation depends on three poorly mapped transfer curves: input modality (degrees of freedom), sensor, and environment complexity; General Intuition collapses the first two by using game-controller actions and vision only.

## Links

- [World model vs video model demo (Pim DeWitte)](https://www.pimdewitte.com/graphics/wm.html) — Interactive comparison: a world model predicts the next frame from the agent's action, so an RL policy can learn by trial and error, while a video model predicts frames with no action input and so cannot close the feedback loop.
- [General Intuition](https://www.generalintuition.com/) — The authors' company, building World Models and agents from action-labelled gaming clips. (not read: fetch limit)
- [AMI Labs raises $1.03B (TechCrunch)](https://techcrunch.com/2026/03/09/yann-lecuns-ami-labs-raises-1-03-billion-to-build-world-models/) — Yann LeCun's AMI Labs raised $1.03B at a $3.5B valuation; its CEO predicts "World Model" will become the next fundraising buzzword. (not read: fetch limit)
- [AMI Labs](https://amilabs.xyz/) — LeCun's company pursuing JEPA-style latent World Models. (not read: fetch limit)
- [World Labs](https://www.worldlabs.ai/) — Fei-Fei Li's company, focused so far on persistent 3D world generation rather than action-conditioned models. (not read: fetch limit)
- [Jim Fan on World Models (post on X)](https://x.com/DrJimFan/status/2018754323141054786) — NVIDIA's robotics lead predicts 2026 is the year Large World Models lay real foundations for robotics, beyond "AI video slop". (not read: failed)
- [Plato, Republic Book VII (Allegory of the Cave)](https://web.sbu.edu/theology/bychkov/plato%20republic%207.pdf) — The cave allegory used as the essay's metaphor for models that only see shadows of reality. (not read: fetch limit)
- [Zhuangzi's Butterfly Dream](https://www2.hawaii.edu/~freeman/courses/phil494/10.%20Zhuangzi's%20Butterfly%20Dream.pdf) — The Daoist passage on not knowing whether one is dreaming. (not read: fetch limit)
- [Philip K. Dick, 1977 Metz speech (YouTube)](https://youtu.be/DQbYiXyRZjM?t=1080) — Dick claims we live in a computer-programmed reality. (not read: failed)
- [Making the World Differentiable (Schmidhuber, 1990)](https://people.idsia.ch/~juergen/FKI-126-90_%28revised%29bw_ocr.pdf) — Early proposal of an RNN that learns to predict a world and trains an agent inside it. (not read: fetch limit)
- [Jürgen Schmidhuber's home page](https://people.idsia.ch/~juergen/) — Research page of the World Models pioneer. (not read: fetch limit)
- [The Bitter Lesson (Richard Sutton)](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) — Sutton's essay that general methods which scale with compute beat hand-built human knowledge. (not read: fetch limit)
- [Dyna, an Integrated Architecture for Learning, Planning, and Reacting (Sutton, 1991)](https://dl.acm.org/doi/pdf/10.1145/122344.122377) — Unifies learning, planning and reacting: learn a model, practise in it, act in the world, loop. (not read: fetch limit)
- [World Models (Ha and Schmidhuber, 2018)](https://arxiv.org/pdf/1803.10122) — Vision (VAE) + memory (RNN) + tiny controller; the agent trained entirely inside the model's dreams transferred to the real game. (not read: fetch limit)
- [Donald Hoffman](https://sites.socsci.uci.edu/~ddhoff/) — Cognitive scientist who argues perception is a simplified interface, not reality. (not read: fetch limit)
- [Claude's hand-clapping simulation](https://claude.ai/public/artifacts/68a7ee40-63fe-4485-9484-93a23843d009) — A code-only simulation of hands clapping, shown to illustrate how poorly code captures physical reality. (not read: fetch limit)
- [The Glass Bead Game (Hermann Hesse)](https://www.amazon.com/Glass-Bead-Game-Magister-Novel/dp/0312278497) — Novel about a society of pure symbol manipulation, the essay's analogy for LLMs. (not read: fetch limit)
- [Ai2](https://allenai.org/) — Allen Institute for AI, which released MolmoBot, a robotics model suite trained only in simulation. (not read: fetch limit)
- [Ai2 on sim-to-real transfer (post on X)](https://x.com/allen_ai/status/2031752021355667830) — Claims zero-shot sim-to-real transfer for manipulation works. (not read: failed)
- [Dhruv Shah on MolmoBot (post on X)](https://x.com/shahdhruv_/status/2032110932076450082) — A purely sim-trained policy beat state-of-the-art VLAs trained on thousands of hours of real data, for easily simulated tasks. (not read: failed)
- [NVIDIA adds Cosmos Policy world foundation models (The Robot Report)](https://www.therobotreport.com/nvidia-adds-cosmos-policy-world-foundation-models/) — Example of another lab building policies on World Model foundations. (not read: fetch limit)
- [The next big thing will start out looking like a toy (Chris Dixon)](https://cdixon.org/2010/01/03/the-next-big-thing-will-start-out-looking-like-a-toy) — Disruptive technologies first look like toys. (not read: fetch limit)
- [Model Based Reinforcement Learning for Atari (SimPLe)](https://arxiv.org/pdf/1903.00374) — Introduced the Atari 100k benchmark (about two hours of play); SimPLe learned 26 games with better sample efficiency. (not read: fetch limit)
- [DreamerV2](https://arxiv.org/pdf/2010.02193) — RSSM with discrete latents; first World Model agent at human level across 55 Atari games, trained in imagination on one GPU. (not read: fetch limit)
- [MuZero in Nature](https://www.nature.com/articles/s41586-020-03051-4) — Plans in self-invented latent states, learning rules, dynamics and value from scratch; matched AlphaZero on Go, chess and shogi and handled 57 Atari games. (not read: fetch limit)
- [MuZero pre-print](https://arxiv.org/abs/1911.08265) — arXiv version of the MuZero paper. (not read: fetch limit)
- [A Path Towards Autonomous Machine Intelligence (LeCun)](https://openreview.net/pdf?id=BZ5a1r-kVsf) — Position paper introducing JEPA: predict abstract representations of the future, not pixels. (not read: fetch limit)
- [IRIS](https://arxiv.org/pdf/2209.00588) — World modelling as GPT-style language modelling over discrete image and action tokens; first to beat humans on Atari 100k with the same two hours of data. (not read: fetch limit)
- [Programming a Computer for Playing Chess (Shannon, 1950)](https://vision.unipv.it/IA1/ProgrammingaComputerforPlayingChess.pdf) — One of AI's founding papers, an example of games driving AI. (not read: fetch limit)
- [Playing Atari with Deep Reinforcement Learning (DQN)](https://arxiv.org/abs/1312.5602) — DeepMind playing Atari from raw pixels with deep RL. (not read: fetch limit)
- [Demis Hassabis on gamer intuition (YouTube)](https://www.youtube.com/watch?v=P_fHJIYENdI&t=476s) — The quote about mimicking the intuition of amateur gamers that General Intuition is named after. (not read: failed)
- [2024 Nobel Prize in Chemistry](https://www.nobelprize.org/prizes/chemistry/2024/summary/) — Awarded in part to Hassabis and Jumper for AlphaFold. (not read: fetch limit)
- [GAIA-1 (Wayve)](https://arxiv.org/abs/2309.17080) — 9B-parameter generative driving World Model conditioned on actions and text; showed LLM-style scaling laws hold for visual World Models. (not read: fetch limit)
- [DIAMOND](https://arxiv.org/pdf/2405.12399) — Diffusion-based World Model; richer visuals gave better agents, and it produced a playable Counter-Strike engine from about 87 hours of footage on one GPU. (not read: fetch limit)
- [Multiverse (post on X)](https://x.com/j0nathanj/status/1920516649511244258) — First AI-generated multiplayer game, built on DIAMOND. (not read: failed)
- [Alakazam (post on X)](https://x.com/hugothomel/status/2018775400021897248) — Billed as the first "World Model game engine", also DIAMOND-based. (not read: failed)
- [GAIA-2 (Wayve)](https://arxiv.org/pdf/2503.20523) — Latent diffusion with flow matching for multi-camera driving simulation, generating rare and dangerous scenarios. (not read: fetch limit)
- [Genie (Google DeepMind)](https://arxiv.org/pdf/2402.15391) — 11B model that learned an action space from unlabelled platformer videos and turns any image into a playable world. (not read: fetch limit)
- [Sora (OpenAI)](https://openai.com/index/sora/) — Video generation framed as a "world simulator", but not interactive. (not read: fetch limit)
- [Sora 2 (OpenAI)](https://openai.com/index/sora-2/) — The 2025 follow-up video model. (not read: fetch limit)
- [Veo (Google DeepMind)](https://deepmind.google/models/veo/) — Google's video model, the base Genie 3 was built on. (not read: fetch limit)
- [Learning to Drive from a World Model (comma.ai)](https://arxiv.org/pdf/2504.19077) — Driving policy trained entirely inside a learned World Model and shipped in openpilot; beat imitation learning and simulator-trained policies. (not read: fetch limit)
- [V-JEPA 2 (Meta)](https://arxiv.org/pdf/2506.09985) — 1.2B model pre-trained on over a million hours of video, fine-tuned on 62 hours of robot data; zero-shot pick-and-place planning in latent space, in seconds. (not read: fetch limit)
- [SIMA 2 (Google DeepMind)](https://arxiv.org/pdf/2512.04797) — Gemini fine-tuned into an agent for 3D games that reasons about goals and generalises to unseen worlds. (not read: fetch limit)
- [World Labs funding 2026](https://www.worldlabs.ai/blog/funding-2026) — World Labs raised $1B at a $5.4B post-money valuation. (not read: fetch limit)
- [AMI Labs funding announcement (post on X)](https://x.com/amilabs/status/2031234832454324639) — The $1.03B raise. (not read: failed)
- [General Intuition's $133.7M seed (TechCrunch)](https://techcrunch.com/2025/10/16/general-intuition-lands-134m-seed-to-teach-agents-spatial-reasoning-using-video-game-clips/) — Seed round to teach agents spatial reasoning from game clips. (not read: fetch limit)
- [Decart raises $100M (Fortune)](https://fortune.com/2025/08/07/exclusive-decart-raises-100-million-at-a-3-1-billion-valuation-chasing-the-future-of-real-time-creative-ai/) — $3.1B valuation for real-time generative worlds. (not read: fetch limit)
- [Physical Intelligence valued at $5.6B (Bloomberg)](https://www.bloomberg.com/news/articles/2025-11-20/robotics-startup-physical-intelligence-valued-at-5-6-billion-in-new-funding) — $600M round for robot foundation models. (not read: paywall)
- [Wayve raises $1.2B (TechCrunch)](https://techcrunch.com/2026/02/24/self-driving-tech-startup-wayve-raises-1-2b-from-nvidia-uber-and-three-automakers/) — $8.6B valuation, backed by NVIDIA, Uber and automakers. (not read: fetch limit)
- [Waymo and World Models (post on X)](https://x.com/shlomifruchter/status/2019820532485808329) — DeepMind World Model work feeding Waymo. (not read: failed)
- [Shane Gu on Video Thinking (post on X)](https://x.com/shaneguML/status/2019279637827010878) — Reasoning behind DeepMind's "Video Thinking" team. (not read: failed)
- [Jack Parker-Holder on Video Thinking (post on X)](https://x.com/jparkerholder/status/2019017372879786210) — Same, from the Genie lead. (not read: failed)
- [Odyssey](https://odyssey.ml/) — "A world simulator that dreams in video", steerable mid-stream by prompts. (not read: fetch limit)
- [Funny video-model clip 1 (post on X)](https://x.com/markgadala/status/2029398144958537973) — Example of current video models' output. (not read: failed)
- [Funny video-model clip 2 (post on X)](https://x.com/markgadala/status/2029036627624878341) — Another example. (not read: failed)
- [Runway Gen-4.5](https://runwayml.com/research/introducing-runway-gen-4.5) — One of the leading video generation models. (not read: fetch limit)
- [Runway GWM-1](https://runwayml.com/research/introducing-runway-gwm-1) — Runway's "General World Model", interactive and real-time. (not read: fetch limit)
- [Marble (World Labs)](https://www.worldlabs.ai/blog/marble-world-model) — Generates and edits persistent 3D environments from text, images or video; not action-conditioned yet. (not read: fetch limit)
- [World Labs generating frames directly (post on X)](https://x.com/theworldlabs/status/2019454593957319161) — World Labs exploring frame-generating models instead of splats. (not read: failed)
- [Yann LeCun's new venture AMI Labs (MIT Technology Review)](https://www.technologyreview.com/2026/01/22/1131661/yann-lecuns-new-venture-ami-labs/) — LeCun: generative models that predict every detail will fail; "JEPA is not generative AI". (not read: fetch limit)
- [LeJEPA](https://arxiv.org/abs/2511.08544) — A newer method that makes JEPA training more practical and closes the gap. (not read: fetch limit)
- [Moonlake](https://moonlakeai.com/) — Latent World Model lab from Chris Manning, Ian Goodfellow and Fan-Yun Sun: generate games to collect action data, then train in symbolic space. (not read: fetch limit)
- [Moonlake on its approach (post on X)](https://x.com/moonlake/status/2029983120087470545) — The co-founders' explanation of the hybrid plan. (not read: failed)
- [Genie 3 (Google DeepMind)](https://deepmind.google/models/genie/) — Interactive generative World Model that responds to actions in real time. (not read: fetch limit)
- [Wayve](https://wayve.ai/) — Leader in generative World Models for driving; dreams edge cases offboard and distils them into an onboard policy. (not read: fetch limit)
- [Wayve driving in Japan (post on X)](https://x.com/alexgkendall/status/2034320421412295112) — Zero-shot drive on Japanese roads. (not read: failed)
- [Decart](https://decart.ai/) — Real-time generative simulation; playable worlds. (not read: fetch limit)
- [Oasis (Decart)](https://oasis.decart.ai/introduction) — Playable model where each step reshapes the environment. (not read: fetch limit)
- [Decart and Etched Oasis (InfoQ)](https://www.infoq.com/news/2024/11/decart-etched-oasis/) — Decart plans to run on Etched Sohu transformer ASICs for lower latency. (not read: fetch limit)
- [Runway video progress (post on X)](https://x.com/runwayml/status/2034284298769985914) — Runway's latest video model progress. (not read: failed)
- [RT-2: Vision-Language-Action Models](https://robotics-transformer2.github.io/) — DeepMind's paper that coined VLA: a VLM with an action head for robot control. (not read: fetch limit)
- [Not Boring primer on robots](https://www.notboring.co/p/robot-steps) — Packy and Evan Beard's essay on small-step versus giant-leap robotics. (not read: fetch limit)
- [Small steps, small models, big value (Not Boring)](https://www.notboring.co/i/184546099/small-steps-small-models-big-value) — Evan Beard's "spicy take" that VLAs win because of the trillions already spent on LLM infrastructure, with their limits (tokens versus continuous actions). (not read: fetch limit)
- [Physical Intelligence](https://www.pi.website/) — Robot foundation model company betting on VLAs. (not read: fetch limit)
- [pi0: Our First Generalist Policy](https://www.pi.website/blog/pi0) — Trained on seven robot platforms and 68 tasks (laundry, dishes, boxes). (not read: fetch limit)
- [pi0.5: a VLA with Open-World Generalization](https://www.pi.website/blog/pi05) — Works in unseen homes. (not read: fetch limit)
- [pi*0.6: a VLA that Learns from Experience](https://www.pi.website/blog/pistar06) — Learns from real-world mistakes. (not read: fetch limit)
- [pi*0.6 making espresso (YouTube)](https://www.youtube.com/watch?v=iG2fHqa6ohk) — Demo video. (not read: failed)
- [pi*0.6 folding boxes (YouTube)](https://www.youtube.com/watch?v=d1obFDstuVQ) — Demo video. (not read: failed)
- [pi*0.6 folding laundry (YouTube)](https://www.youtube.com/watch?v=ZpHapIlJnMo) — Demo video. (not read: failed)
- [VLAs with Long and Short-Term Memory (Physical Intelligence)](https://www.pi.website/research/memory) — Multi-scale Embodied Memory lets robots do long multi-step tasks and retry differently after failures. (not read: fetch limit)
- [Competing Technologies, Increasing Returns, and Lock-In (W. Brian Arthur)](https://www.jstor.org/stable/2234208) — The technology adopted first often wins through increasing returns, not superiority. (not read: paywall)
- [The Hardware Lottery (Sara Hooker)](https://arxiv.org/pdf/2009.06489) — Research ideas win when they suit available hardware and software, not because they are better. (not read: fetch limit)
- [Skild AI](https://www.skild.ai/) — Robotics competitor also building on VLAs. (not read: fetch limit)
- [Bob McGrew's Arda (WSJ)](https://www.wsj.com/tech/ai/openais-former-research-chief-aims-to-automate-manufacturing-with-ai-8871f265) — Former OpenAI research chief raising $70M to train factory robots from floor video. (not read: paywall)
- [Ex-DeepMind researchers raising $100M for World Models (The Information)](https://www.theinformation.com/briefings/exclusive-ex-google-deepmind-researchers-raising-100-million-build-world-models) — Danijar Hafner and Wilson Yan's Embo. (not read: paywall)
- [SIMA 2 video (YouTube)](https://www.youtube.com/watch?v=Zphax4f6Rls) — DeepMind's SIMA 2 announcement video. (not read: failed)
- [The world's first GPU: NVIDIA GeForce 256 (NVIDIA blog)](https://blogs.nvidia.com/blog/first-gpu-gaming-ai/) — How a gaming chip became the AI workhorse. (not read: fetch limit)
- [Large-scale Deep Unsupervised Learning using GPUs (Raina, Madhavan, Ng)](https://robotics.stanford.edu/~ang/papers/icml09-LargeScaleUnsupervisedDeepLearningGPU.pdf) — 2009 paper showing GPUs speed up unsupervised deep learning 70-100x. (not read: fetch limit)
- [Growing Medal to tens of millions (The Split)](https://www.thespl.it/p/growing-medal-to-tens-of-millions) — Pim DeWitte's story from private RuneScape servers to Medal. (not read: fetch limit)

## Packages and tools

- [openpilot](https://github.com/commaai/openpilot) — comma.ai's open-source driver assistance system, now running a policy trained inside a World Model · area: ai-llm
- [Genie 3](https://deepmind.google/models/genie/) — DeepMind's interactive generative World Model · area: ai-llm
- [Marble](https://www.worldlabs.ai/blog/marble-world-model) — World Labs' 3D world generator · area: ai-llm
- [Runway GWM-1](https://runwayml.com/research/introducing-runway-gwm-1) — Runway's real-time interactive World Model · area: ai-llm

## Worth learning next

- Model-based RL basics: Dyna, Dreamer and MuZero, and how planning in a learned model differs from model-free RL.
- JEPA and self-supervised representation learning, including how collapse is prevented.
- Diffusion and flow matching for video, and why they avoid the "blurry average" of MSE prediction.

## Source

- Issue on the web: https://www.notboring.co/p/world-models
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d062c62bbc1224)
