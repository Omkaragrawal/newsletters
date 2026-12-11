---
title: "The Hidden Cost of JSON: Why Binary Schemas Are Reshaping Backend APIs"
source: "The Backend Developers"
date: 2026-12-10
topic: backend-apis
tags: [serialization, protobuf, avro, json, performance]
link: "https://thebackenddevelopers.substack.com/p/the-hidden-cost-of-json-why-binary"
---

## Summary

Argues that JSON's real cost at scale is CPU and garbage-collection pressure from text parsing, not payload size. Schema-based binary formats (Protobuf, Avro, Thrift) remove repeated key names by agreeing on the contract up front, which is where the savings come from; schemaless binary like MessagePack gains little. It shows a minimal Protobuf endpoint and ends with a decision framework, noting the cited benchmark figures are older baselines to verify against your own workload.

## Key takeaways

- Parsing cost (scanning quotes and braces, allocating key strings, GC churn) is what hurts throughput and p99 latency; bandwidth overhead is largely fixed by compression.
- The schema, not "binary", is the win: field numbers replace key names. Cited ballparks are 3-10x smaller payloads, 2-5x throughput and 30-60% less CPU versus JSON.
- MessagePack is schemaless and still encodes keys, so it is only marginally better than JSON.
- JSON forces binary data into base64 (+33% size); binary schemas carry raw bytes.
- Use binary schemas for high-throughput, latency-critical or binary-heavy internal services with stable contracts; keep JSON for public developer APIs, low traffic, polyglot inspectability and fast-changing prototypes.
- gRPC runs on Protobuf; Kafka and Kinesis pipelines commonly use Avro for schema evolution. If staying on JSON, faster parsers (simdjson) narrow the gap. Benchmark with your own payloads.

## Worth learning next

- Avro or Protobuf with a schema registry for Kafka topics, including compatibility modes.
- gRPC in Node.js (`@grpc/grpc-js`) versus JSON over HTTP for internal service calls, with a load test.
