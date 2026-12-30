# Cost — detail

Measured on the development laptop (AMD Ryzen 7 260, 2 threads, while other jobs kept the CPU near 100 %). Render a film's sounds in one process and keep the takes: the lock and its cache are made for that.

| step (one process) | time |
|---|---|
| `import earshot.forge.bank` + load the bank | 1.3 s (3 s on a cold disk) |
| first render in the process (recipe import, numba kernels from their cache) | 10 s (25–45 s the first time after an install, while numba compiles) |
| the same render again, warm | 54 ms |
| warm render / render + audit: UI sounds (click, tap, pop-in, key, ding) | 40–65 ms / 80–160 ms |
| warm render / render + audit: whooshes, swipes, bells, sub drops | 0.1–0.45 s / 0.25–0.8 s |
| warm render / render + audit: pluck (3 s), impact (4.8 s) | 1.0–1.1 s / 1.4–2.2 s |
| a targeted whoosh (dur + apex: up to 3 renders + audit) | 1.9 s |
| render + audit, median over the 186 forge sounds and plucks (a cold process per batch) | 0.5 s |
| `kit render`, whole preset, fresh process | calm 34 s (64 takes), crisp 22 s (64), minimal 9 s (63), with the fitted sounds (inside the process, numba kernels cached; the first run after an install adds the compile); launch 41 s (72 takes, 0.4.0, one thread) |
| `kit render`, everything cached | 3–5 s (the process start; 0.1–0.6 s inside it) |
