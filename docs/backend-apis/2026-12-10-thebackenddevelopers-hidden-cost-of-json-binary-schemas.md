---
title: "The Hidden Cost of JSON: Why Binary Schemas Are Reshaping Backend APIs"
source: "The Backend Developers"
date: 2026-12-10
topic: backend-apis
tags: [serialization, protobuf, avro, json, performance]
link: "https://thebackenddevelopers.substack.com/p/the-hidden-cost-of-json-why-binary"
gmail_thread: "1a25c2efdedb0051"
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

## Links

### References & Citations

- [Protobuf Basics: Python (Protocol Buffers Documentation)](https://protobuf.dev/getting-started/pythontutorial/) — Google's beginner tutorial: define messages in a .proto file, compile with protoc, and use the generated Python classes to write, read and serialize an address book, framed as a better option than pickle, ad-hoc strings or XML.
- [protobuf-serialization-py (GitHub)](https://github.com/alvinchow86/protobuf-serialization-py) — An MIT-licensed Python library for turning Python objects into protobuf3 messages with class-based serializers, using Google's wrapper types so None values survive the round trip.
- [naushadS/protobuf-python (GitHub)](https://github.com/naushadS/protobuf-python) — A small Python demo repo with a sample .proto schema and generated code, plus scripts that convert person records between Python dicts, JSON and Protobuf binary and compare the resulting sizes.
- [FastAPI Protobuf: Serialize and Deserialize (MojoAuth Dev Guides)](https://mojoauth.com/dev-guides/serialize-and-deserialize-protobuf-with-fastapi) — A guide to generating Python classes with protoc and using them in FastAPI endpoints, with common errors such as a missing proto3 syntax line, an old protoc, or a DecodeError when the bytes don't match the schema.
- [How to Use Protocol Buffers in Python: Complete Tutorial](https://jsontotable.org/blog/protobuf/python-protobuf-guide) — A step-by-step Python setup for Protobuf (library, compiler, schema, generated classes) that goes on to serialization, JSON conversion, a Flask example, best practices and troubleshooting.
- [Python Protobuf: Serialize and Deserialize (MojoAuth Dev Guides)](https://mojoauth.com/dev-guides/serialize-and-deserialize-protobuf-with-python) — A shorter companion guide on writing .proto schemas, generating classes with protoc and converting messages to and from bytes in plain Python.
- [Python Protobuf Examples (Bembew)](https://www.bembew.net/en/article/python-protobuf-examples.html) — Cited by the article as a further set of Python Protobuf code examples. (summary from the article)
- [protobuf-serialization (PyPI)](https://pypi.org/project/protobuf-serialization/) — The PyPI page for the same serializer library (v0.1.2), which converts Django or SQLAlchemy models and dicts to protobuf3 messages and back for gRPC use.
- [protobuf.js (GitHub)](https://github.com/protobufjs/protobuf.js/) — A JavaScript and TypeScript Protobuf library for Node.js and browsers that works from .proto files without protoc, offering runtime reflection or static code generation and passing the official conformance suite.
- [protobuf.js API documentation](https://protobufjs.github.io/protobuf.js/) — The library's docs, covering installation, loading schemas, encoding and decoding, code generation, RPC services and benchmarks against other JavaScript implementations.
- [Google Protocol Buffers: JavaScript Example (Stack Overflow)](https://stackoverflow.com/questions/6912981/google-protocol-buffers-javascript-example) — A Q&A cited for using Protobuf from JavaScript on the client side. (summary from the article)
- [grpc-web-fetch (GitHub)](https://github.com/savasozer/grpc-web-fetch) — A public fork of the official grpc-web project, the JavaScript library that lets browser clients call gRPC services through a proxy such as Envoy; its README covers installing from npm, generating client code with protoc, deadlines, TypeScript and an Echo demo, and notes that only unary and server-streaming calls work.
- [Use protobuf.js in a browser app (Stack Overflow)](https://stackoverflow.com/questions/50566292/use-protobuf-js-in-a-browser-app) — A Q&A cited for loading protobuf.js in the browser without a protoc step. (summary from the article)
- [JavaScript Generated Code (protobuf-javascript)](https://protobuf.dev/protobuf-javascript/) — Reference for the JavaScript code protoc generates: Closure versus CommonJS imports, compiler options, accessors for each field kind, enums, Any and the binary serialization methods.
- [Protobuf to Fetch Client Generator (@metaengine/protobuf-fetch)](https://www.metaengine.eu/packages/protobuf-fetch) — A code generator that turns proto3 schemas into dependency-free TypeScript clients that call gRPC or Connect services with the native Fetch API.

## Packages and tools

- [Protocol Buffers](https://protobuf.dev/) — Google's schema-based binary format and protoc compiler; the post builds a FastAPI endpoint with SerializeToString and ParseFromString · area: data-validation
- [Apache Avro](https://avro.apache.org/) — Schema-based binary format favoured in Kafka and Kinesis pipelines for schema evolution · area: data-validation
- [Apache Thrift](https://thrift.apache.org/) — Schema-based RPC and serialization framework for polyglot internal services · area: http-networking
- [MessagePack](https://msgpack.org/) — Schemaless binary format; still encodes keys, so the post says it gains little over JSON · area: utilities
- [gRPC](https://grpc.io/) — RPC framework built on Protobuf · area: http-networking
- [protobufjs](https://www.npmjs.com/package/protobufjs) — JavaScript Protobuf library with runtime reflection, so browsers can skip protoc · area: data-validation
- [@metaengine/protobuf-fetch](https://www.npmjs.com/package/@metaengine/protobuf-fetch) — Generates TypeScript clients from proto3 schemas that call services through fetch() · area: build-tooling
- [FastAPI](https://fastapi.tiangolo.com/) — Python web framework used for the binary request/response example with application/x-protobuf · area: web-frameworks
- [Pydantic](https://docs.pydantic.dev/) — Python data-validation library the post compares the .proto workflow to · area: data-validation
- [protobuf-serialization](https://pypi.org/project/protobuf-serialization/) — Python serializers that map objects and dicts to protobuf3 messages · area: data-validation
- [simdjson](https://simdjson.org/) — SIMD JSON parser running at gigabytes per second, suggested for teams that stay on JSON · area: utilities
- [Apache Kafka](https://kafka.apache.org/) — Event streaming platform named as a common home for Avro schemas · area: messaging-queues
- [Amazon Kinesis](https://aws.amazon.com/kinesis/) — AWS streaming service named alongside Kafka for Avro-based schema evolution · area: messaging-queues

## Worth learning next

- Avro or Protobuf with a schema registry for Kafka topics, including compatibility modes.
- gRPC in Node.js (`@grpc/grpc-js`) versus JSON over HTTP for internal service calls, with a load test.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/the-hidden-cost-of-json-why-binary
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25c2efdedb0051)
