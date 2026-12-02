---
topic: pipelines/caching
status: adopted
findings:
- F-0012
- F-0013
- F-0014
- F-0015
adopted: 2026-12-02
---
Pipeline cache keys must include the render target formats to prevent wrong-format writes when pipelines differ only in those formats (F-0012). Additionally, root signature changes invalidate every pipeline built on them, and reusing a cached pipeline across a layout change causes resources to bind to the wrong slots, meaning pipelines must be rebuilt when the root signature layout changes (F-0015). For persisted caches, files written by one driver version and read by another can produce invalid pipelines on load, so keying the cache file by driver version avoids these creation failures (F-0014). Finally, moving pipeline compilation to a background worker thread with a placeholder until completion removes the frame stalls encountered on first use (F-0013).
