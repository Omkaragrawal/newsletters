---
title: "Design Systems for Software Engineers"
source: "The Pragmatic Engineer"
date: 2026-01-13
topic: architecture
tags: [design-systems, frontend, react, component-libraries, engineering-teams]
link: "https://newsletter.pragmaticengineer.com/p/design-systems-for-software-engineers"
gmail_thread: "19bb87d66e2b8599"
---

## Summary

A guest deep dive by Michael Abernethy, principal frontend engineer at Rubrik, on design system engineering: what a design system is, how Rubrik built its 90+ component React library ("Aura") after the CTO said the product looked "like a college project", where AI helps and doesn't, and when a team should just use an off-the-shelf library instead. The free email covers the wake-up call, what a design system is and its benefits; the build guide, AI section and getting-started steps are for paid subscribers.

## Key takeaways

- A design system is the product's brand in code: rules, patterns, colours, fonts, spacing and reusable components plus the docs that define them. A design system engineering (DSE) team turns designers' Figma work into a standalone component library (React, iOS, Android) used across the product line.
- Even a button needs dozens of decisions (colour and text contrast, height, radius, shadow, font, icons, focus/hover/click states, loading and disabled states, mobile, accessibility, right-to-left); a simple system has 15 to 20 components and a complex one 50 to 100, so budget real time.
- The payoff: faster delivery from reuse, an instant visual quality lift, full-stack engineers able to contribute to the frontend without deep CSS skills, a "premium" feel that supports enterprise pricing, and a shared vocabulary between design, product and engineering.
- A design system usually appears after product-market fit, once 10+ designers and frontend engineers make the UI inconsistent; startups and small teams are better off with a pre-built library such as Material UI, Chakra UI or Base UI.
- AI helps with parts of design system work but not with generating a consistent system itself; emerging uses include Figma's MCP server and design-system subagents (paid section).

## Links

- [Uber's Base design system](https://base.uber.com/6d2425e9f/p/294ab4-base-design-system) — Base 2.0's public site: getting started, foundations, visual language, components, interaction patterns and vertical-specific extensions, each with usage and accessibility guidance.
- [Base design system FAQs](https://base.uber.com/6d2425e9f/p/758d25-faqs) — FAQ section of Uber's Base site; only the shared description of Base as Uber's common interface foundation loaded. (not read: failed)
- [Rubrik Security Cloud at the Red Dot awards](https://www.red-dot.org/project/rubrik-security-cloud-66740) — Award entry for the redesigned product. (not read: failed)
- [Rubrik Security Cloud, UX Design Awards 2023](https://ux-design-awards.com/winners/2023-2-rubrik-security-cloud) — Winner entry describing a data-protection UI that makes complex risk and recovery data readable, built by product, design and engineering together.
- [Passing props to a component (React docs)](https://react.dev/learn/passing-props-to-a-component) — How parents pass props to children, destructuring, default values, JSX spread and the `children` prop; cited in the paid part of the guide.
- [Debouncing and throttling in React](https://www.developerway.com/posts/debouncing-in-react) — Deep dive on debounce vs throttle for search and autosave inputs, and how to keep debounced callbacks stable across re-renders; cited in the paid part.
- [Storybook](https://storybook.js.org/) — Tool for building, testing and documenting UI components in isolation, with automated docs and CI checks.
- [Chromatic](https://www.chromatic.com/) — Visual regression, accessibility and interaction testing service for Storybook components, with review assignment for UI changes.

## Packages and tools

- [storybook](https://www.npmjs.com/package/storybook) — Component workshop for developing and documenting UI components in isolation. · area: frontend-ui
- [Chromatic](https://www.chromatic.com/) — Visual testing and review for Storybook component libraries. · area: testing
- [@mui/material](https://www.npmjs.com/package/@mui/material) — Material UI, a pre-built React component library suggested for small teams. · area: frontend-ui
- [@chakra-ui/react](https://www.npmjs.com/package/@chakra-ui/react) — Chakra UI React component library. · area: frontend-ui
- [Base UI](https://base-ui.com/) — Unstyled, accessible React components. · area: frontend-ui
- [Figma](https://www.figma.com/) — Design tool where the design system is defined; its MCP server lets AI agents read designs. · area: frontend-ui

## Worth learning next

- The same "shared library with strict standards" idea for backend: an internal Node.js package for logging, errors and HTTP clients that every service uses.
- Storybook plus visual regression tests if you own any admin UI.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/design-systems-for-software-engineers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bb87d66e2b8599)
