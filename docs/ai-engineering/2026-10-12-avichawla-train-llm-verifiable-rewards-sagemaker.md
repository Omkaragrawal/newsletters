---
title: "How to Train an LLM With Verifiable Rewards on SageMaker AI"
source: "Daily Dose of Data Science"
date: 2026-10-12
topic: ai-engineering
tags: [fine-tuning, grpo, aws, evals, model-serving]
link: "https://blog.dailydoseofds.com/p/how-to-train-an-llm-with-verifiable"
gmail_thread: "1a12d378c4b74f70"
---

## Summary

A hands-on walkthrough (AWS-partnered) of Reinforcement Learning from Verifiable Rewards (RLVR) on Qwen3 0.6B using SageMaker AI's serverless model customization. Instead of curating ideal reasoning traces, the training data holds a question plus a checkable answer, and a Python reward function scores sampled responses; GRPO then pushes up the better responses in each group. The article covers dataset prep from GSM8K, reward design and its failure modes, registering the reward as a SageMaker Evaluator, training LoRA adapters, benchmark evaluation and deploying to a real-time endpoint.

## Key takeaways

- RLVR fits tasks with a cheap, reliable verifier (math answers, unit tests for code, schema checks for extraction); it moves supervision into the reward function, which becomes part of the spec.
- GRPO drops PPO's separate value model by using the relative rewards within a sampled group as the baseline; DPO avoids online RL by learning from preferred/rejected pairs.
- Example shaped reward: 0.6 correctness + 0.2 parseable + 0.1 format marker + 0.1 non-trivial reasoning; risk is a model earning 0.4 without the right answer, so graph components separately and watch whether response length rises faster than accuracy.
- Treat the reward function as product code: unit tests, versioning (registered Evaluator ARN), and per-metric monitoring in MLflow.
- Fix the evaluation contract before training: same held-out set, prompts and decoding settings for base vs tuned; AWS's paired run went from 0.406 to 0.507 MATH exact match.
- Serving: merged weights on one ml.g5.xlarge via the DJL LMI container with vLLM; delete inference component, model, endpoint and config in reverse order to stop paying for idle capacity.

## Links

- [Amazon SageMaker AI serverless model customization workshop](https://catalog.workshops.aws/workshops/548b5be9-2da8-4c93-82f7-b0b474108ab3/en-US) — AWS Workshop Studio lab the article follows, with an own-account setup page, a CloudFormation template for the Studio domain and MLflow server, and hands-on labs for SFT, DPO, RLVR and RLAIF including the custom-reward RLVR lab. The page needs JavaScript and returned only the Workshop Studio shell (not read: failed)
- [Qwen/Qwen3-0.6B on Hugging Face](https://huggingface.co/Qwen/Qwen3-0.6B) — Model card for the small Apache-2.0 Qwen3 model used in the walkthrough: 28 layers and a 32,768-token context. It can switch between a slower thinking mode for maths, code and logic and a fast chat mode, supports over 100 languages and handles tool use.
- [aws-samples/generative-ai-on-amazon-sagemaker](https://github.com/aws-samples/generative-ai-on-amazon-sagemaker) — AWS sample repo of generative AI examples and workshops for SageMaker and Bedrock. It covers RAG, fine-tuning and model customization (including the serverless customization labs cloned in the article), agents, evaluation and guardrails.
- [SageMaker AI agent plugin (awslabs/agent-plugins)](https://github.com/awslabs/agent-plugins/tree/main/plugins/sagemaker-ai) — Part of an AWS collection of plugins that give coding agents such as Claude Code, Codex and Cursor skills for building on AWS. The sagemaker-ai plugin adds guidance for creating, training, evaluating and deploying models on SageMaker AI.

## Packages and tools

- [Amazon SageMaker AI](https://aws.amazon.com/sagemaker/ai/) — AWS's managed ML platform; its serverless model customization runs RLVR jobs without choosing instances and registers reward functions as Evaluators · area: ai-llm
- [SageMaker Python SDK](https://pypi.org/project/sagemaker/) — Python SDK used for datasets, Evaluator, RLVRTrainer, BenchMarkEvaluator and endpoint resources; the walkthrough pins sagemaker 3.23.0 · area: ai-llm
- [datasets](https://pypi.org/project/datasets/) — Hugging Face library used to stream the GSM8K training samples · area: utilities
- [scikit-learn](https://scikit-learn.org/) — Used for train_test_split to make the train, validation and held-out splits with a fixed seed · area: utilities
- [boto3](https://pypi.org/project/boto3/) — AWS SDK for Python, used for the SageMaker client that lists model packages · area: devops-infra
- [MLflow](https://mlflow.org/) — Experiment tracking; the managed MLflow server records aggregate and per-component reward metrics · area: observability
- [AWS CloudFormation](https://aws.amazon.com/cloudformation/) — Infrastructure-as-code service whose template creates the networking, IAM role, Studio domain and MLflow server · area: devops-infra
- [JupyterLab](https://jupyter.org/) — Notebook environment inside SageMaker Studio where the five lab notebooks run · area: utilities
- [DJL Serving (LMI container)](https://github.com/deepjavalibrary/djl-serving) — Deep Java Library serving container used for the real-time endpoint, configured with the vLLM backend · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM inference engine used as the LMI container's backend to serve the merged model on one ml.g5.xlarge · area: ai-llm
- [agent-plugins](https://github.com/awslabs/agent-plugins) — AWS plugins and skills for coding agents; the SageMaker AI skills help plan, train, evaluate and deploy customization jobs · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent named as one that can use the SageMaker AI skills · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, also named as compatible with the skills · area: ai-llm
- [Kiro](https://kiro.dev/) — AWS's agentic IDE, the third coding agent named as compatible · area: ai-llm

## Worth learning next

- GRPO vs PPO vs DPO and when each fits a fine-tuning task.
- Reward hacking and how to design verifiers that can't be gamed.
- Deploying and tearing down SageMaker real-time endpoints with infrastructure as code.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-to-train-an-llm-with-verifiable
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a12d378c4b74f70)
