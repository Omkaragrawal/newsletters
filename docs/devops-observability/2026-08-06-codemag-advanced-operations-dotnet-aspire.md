---
title: "CODE Magazine - Advanced Operations Using .NET Aspire"
source: "CODE Magazine"
date: 2026-08-06
topic: devops-observability
tags: [dotnet, observability, opentelemetry, integration-testing, distributed-systems]
link: "https://codemag.com/Article/268051/Advanced-Operations-Using-.NET-Aspire"
gmail_thread: "19fd84c7ddde4015"
---

## Summary

A CODE Magazine article by Joydip Kanjilal on running distributed .NET apps with .NET Aspire. It explains Aspire's two kinds of integrations (hosting integrations that describe containers and cloud resources in the AppHost, and client integrations that wire libraries into a service), then builds a purchase-order app with EF Core, SQL Server, Redis, RabbitMQ and PostgreSQL. Later sections cover observability through the Aspire dashboard and OpenTelemetry, exporting telemetry to Azure Application Insights, and unit and integration testing of the whole distributed app with `Aspire.Hosting.Testing`.

## Key takeaways

- Treat the app's topology as code: one AppHost declares every resource (`AddPostgres`, `AddRedis`, `AddRabbitMQ`, `AddProject<...>`), passes connection details with `WithReference` and orders start-up with `WaitFor`, instead of hand-written connection strings and health-check code in each service.
- Split integrations in two: hosting integrations describe and inject resources (they also work for non-.NET containers such as Node.js), and client integrations (`Aspire.*` NuGet packages) add DI, config, health checks and telemetry to the consuming service.
- A shared ServiceDefaults project gives every service the same OpenTelemetry setup (`AddMeter`, `AddSource`) and `/health` endpoints (`MapDefaultEndpoints`, `WithHttpHealthCheck("/health")`), so logs, metrics and traces look the same everywhere.
- Integration tests can boot the whole distributed app with `DistributedApplicationTestingBuilder`, wait with `WaitForResourceHealthyAsync`, then call a service by resource name through `CreateHttpClient("apiservice")`.
- The online article's samples have inconsistencies (wrong DbContext names, mixed `AddRabbitMq`/`AddRabbitMQ`), so check them before reusing.

## Links

- [Advanced Operations Using .NET Aspire](https://codemag.com/Article/268051/Advanced-Operations-Using-.NET-Aspire) — The full article: integrations (SQL Server, Redis, RabbitMQ), a purchase-order sample with EF Core, the Aspire dashboard's resources, console, structured logs, traces and metrics views, Application Insights export with the Azure Monitor exporters, and unit and integration tests.
- [Visual Studio downloads](https://visualstudio.microsoft.com/downloads/) — Prerequisite listed in the article (Visual Studio 2026, with .NET 10, EF Core, Azure CLI and the Aspire CLI). (not read: fetch limit)

## Packages and tools

- [.NET Aspire](https://github.com/dotnet/aspire) — Opinionated stack for orchestrating, configuring and observing distributed .NET apps from an AppHost project · area: devops-infra
- [Aspire.Hosting.Testing](https://www.nuget.org/packages/Aspire.Hosting.Testing) — Boots an Aspire app in tests for end-to-end integration testing · area: testing
- [Aspire.StackExchange.Redis](https://www.nuget.org/packages/Aspire.StackExchange.Redis) — Aspire client integration for Redis with health checks and telemetry · area: databases-orms
- [Entity Framework Core](https://github.com/dotnet/efcore) — .NET ORM used for the sample's data layer · area: databases-orms
- [Azure.Monitor.OpenTelemetry.Exporter](https://www.nuget.org/packages/Azure.Monitor.OpenTelemetry.Exporter) — Sends OpenTelemetry traces and metrics to Azure Application Insights · area: observability
- [xUnit](https://github.com/xunit/xunit) — .NET test framework used with Moq and FluentAssertions in the article · area: testing

## Worth learning next

- The Node.js equivalent of an Aspire AppHost: Docker Compose or Tilt for local topology, plus a shared OpenTelemetry bootstrap module for every service.
- Booting real dependencies (Postgres, Redis, RabbitMQ or Kafka) in integration tests with Testcontainers for Node.js.

## Source

- Issue on the web: https://codemag.com/Article/268051/Advanced-Operations-Using-.NET-Aspire
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fd84c7ddde4015)
