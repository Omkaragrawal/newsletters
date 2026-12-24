---
title: "Researchers Solved a Decade-old Problem in Object Detection"
source: "Daily Dose of Data Science"
date: 2026-02-20
topic: ml-fundamentals
tags: [object-detection, computer-vision, inference, model-deployment]
link: "https://blog.dailydoseofds.com/p/researchers-solved-a-decade-old-problem"
gmail_thread: "19c782177655861a"
---

## Summary

A short explainer on end-to-end, NMS-free object detection in Ultralytics YOLO26. Classic YOLO models predict many overlapping boxes per object because that helps training, then rely on Non-Maximum Suppression (NMS), a post-processing step outside the network, to keep one box per object. YOLO26 adds a one-to-one head that learns to output a single box per object, alongside the usual one-to-many head, so the network's output can be final with no cleanup code. The newsletter frames this as resolving the long-standing gap between what helps training and what deployment needs, and notes YOLO26 is AGPL for research with commercial licensing. The issue opens with a note that the authors' open-source AI Engineering Hub repo passed 30k GitHub stars with 90+ projects.

## Key takeaways

- NMS lives outside the model, so every deployment target (edge device, TensorRT, mobile) needs its own port of the cleanup logic and tuned IoU and score thresholds; an NMS-free head removes that code and makes latency more deterministic.
- YOLO26 trains two heads on shared weights: one-to-many (several candidates per object, needs NMS) and one-to-one (one box per object, no NMS), and you pick one at inference or export time.
- Trade-off in the official COCO numbers: the one-to-many head with NMS scores about 0.6 to 0.8 mAP higher (for example 40.9 vs 40.1 for YOLO26n), while the one-to-one head is faster.
- Inconsistency to note: the newsletter says the NMS-free head is the default, but the Ultralytics guide says prediction and export default to the one-to-many head and you must pass `nms=False` to get NMS-free output.
- The exported graph fixes the output format, and some formats or quantized TensorRT/LiteRT setups fall back to the one-to-many path, so re-export and check outputs per target.

## Links

- [Understanding End-to-End Detection in Ultralytics YOLO26](https://docs.ultralytics.com/guides/end2end-detection) — Official guide: both heads share backbone and neck and are trained together; `nms=False` selects the one-to-one head; exports default to raw one-to-many outputs unless you set `nms=True` (embed NMS) or `nms=False` (NMS-free, e.g. an `(N, 1000, 6)` tensor); one-to-many is 0.6 to 0.8 mAP better on COCO.
- [Ultralytics YOLO26 model docs](https://docs.ultralytics.com/models/yolo26/) — Model overview with sizes, tasks and benchmarks. (not read: fetch limit)
- [YOLO26: An Analysis of NMS-Free End to End Framework for Real-Time Object Detection (arXiv)](https://arxiv.org/abs/2601.12882) — A third-party review of YOLO26's NMS-free design, DFL-free regression head and new training methods (MuSGD, STAL, ProgLoss); it finds a strong speed-accuracy frontier and more deterministic edge latency, while noting it relies mostly on vendor-reported numbers.
- [Your AI Engineering Hub](https://blog.dailydoseofds.com/p/your-ai-engineering-hub) — The newsletter's post introducing its open-source repo of hands-on AI engineering projects (RAG, MCP, agents, fine-tuning, memory, evals, LLMOps). (not read: fetch limit)
- The issue's list of the authors' crash courses (MCP, agentic systems, RAG, quantization, conformal prediction, causal inference, federated learning, model compression) is only reachable through tracking links. (not read: failed)

## Packages and tools

- [Ultralytics YOLO26](https://docs.ultralytics.com/models/yolo26/) — Real-time object detection model family with an NMS-free one-to-one head; AGPL-3.0 with commercial licences. · area: ai-llm
- [ultralytics](https://github.com/ultralytics/ultralytics) — Python package and CLI for training, predicting and exporting YOLO models. · area: ai-llm
- [AI Engineering Hub](https://github.com/patchy631/ai-engineering-hub) — Open-source collection of 90+ AI engineering projects; passed 30k stars. · area: ai-llm

## Worth learning next

- Serving a vision model behind a Node.js API: ONNX Runtime or TensorRT export, and where post-processing should live.
- Hungarian matching and one-to-one label assignment (as in DETR), the idea behind NMS-free detectors.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/researchers-solved-a-decade-old-problem
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c782177655861a)
