## Outcome

Here is the pure architectural concept—the **"Fan-Out & Fuse"** pattern—to build your own mini Google AI Mode:

## **The Core Concept: "Fan-Out & Fuse"**

Instead of asking an AI to answer a question from memory, your app acts as a **traffic controller** that splits a question apart, gathers evidence from two different types of sources simultaneously, and fuses them into one live response.

## **The 4-Step Loop**

1. **Deconstruct (The Router):**Pass the user's raw prompt to a small, fast LLM whose *only* job is to translate that prompt into two structured lists:
    - **Web Queries:** 3 keyword searches for live, messy web articles.
    - **Entity Lookups:** 1–2 specific nouns (people, places, things) to check against a hard-fact database.
2. **Parallel Fetch (The Speed Trick):**Fire all of those requests asynchronously at the exact same millisecond—never wait for one to finish before starting the next.
    - **Unstructured Track:** Hit a web search API to grab top text snippets and URLs.
    - **Structured Track:** Hit an encyclopedia/graph API (like Wikipedia or Wikidata) to grab verified, static facts.
3. **Context Packing (The Grounding):**Stuff the retrieved web snippets, verified facts, and the user's previous chat messages into a single, hidden prompt with strict rules: *"Answer using only these facts, and attach source links to every claim."*
4. **Token Streaming (The Illusion of Instant Speed):**Send that packed prompt to a fast LLM with streaming enabled so words render on the user's screen the moment the first token is generated, hiding the backend latency.
