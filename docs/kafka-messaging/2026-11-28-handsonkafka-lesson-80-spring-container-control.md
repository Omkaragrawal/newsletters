---
title: "Lesson 80: Spring Container Control"
source: "Hands On Kafka"
date: 2026-11-28
topic: kafka-messaging
tags: [kafka, backpressure, consumer-groups, rebalancing, spring-kafka]
link: "https://handsonkafka.substack.com/p/lesson-80-spring-container-control"
gmail_thread: "1a2206bb882163f1"
---

## Summary

Continues a course on consumer backpressure by unpacking what Spring Kafka's MessageListenerContainer.pause() does under the hood: it sets a flag that any thread can write, and only the container's own poll thread acts on it by calling consumer.pause(). The lesson builds a thin equivalent on top of the previous lesson's flow-control signal and closes a real gap: paused-partition state is lost on a consumer group rebalance unless something reapplies it.

## Key takeaways

- KafkaConsumer is not thread-safe; pause/resume must be executed on the poll thread, so external callers should only set a flag that the poll loop reads.
- A rebalance replaces the consumer's assignment map, and newly assigned partitions start unpaused, even if the same instance gets the same partitions back.
- Without a ConsumerRebalanceListener, the consumer silently resumes full-rate fetching while application state still says "paused", undoing backpressure exactly when load is high.
- Any member joining or leaving the group (including a new instance added to absorb load) triggers this reset.
- Fix: in onPartitionsAssigned, re-check the congestion signal and call consumer.pause() on the new assignment; Spring's container does this automatically.

## Links

- [Lesson 80: Spring Container Control](https://handsonkafka.substack.com/p/lesson-80-spring-container-control) — The lesson itself. The free part explains that Spring Kafka's container pause only sets a flag that the poll thread later acts on, and that paused partitions come back unpaused after a rebalance unless a rebalance listener pauses them again. The rest, including the code walkthrough, is for paid subscribers. (not read: paywall)

## Packages and tools

- [Spring Kafka](https://spring.io/projects/spring-kafka) — Spring's Kafka integration; its MessageListenerContainer handles pause and resume on the poll thread and reapplies pauses after a rebalance · area: messaging-queues
- [Apache Kafka](https://kafka.apache.org) — The event streaming platform; its Java KafkaConsumer is not thread-safe and offers pause, resume and ConsumerRebalanceListener · area: messaging-queues

## Worth learning next

- Pause/resume and backpressure in KafkaJS consumers for Node.js (consumer.pause, heartbeats during long processing).
- Cooperative-sticky rebalancing and static group membership to reduce rebalance churn.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-80-spring-container-control
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2206bb882163f1)
