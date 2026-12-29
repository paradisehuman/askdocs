36 dev questions

| Setting | hit@1 | hit@5 | hit@10 | MRR@10 | MRR vs default (95% CI) | hit@5 shared words | hit@5 paraphrase | chars in top 5 | ms/query |
|---|---|---|---|---|---|---|---|---|---|
| hybrid (default) | 53% | 75% | 89% | 0.639 | - | 100% | 50% | 3016 | 4 |
| vector only | 58% | 81% | 89% | 0.661 | +0.023 (-0.061 to +0.112) | 94% | 67% | 2918 | 4 |
| keyword only (BM25) | 47% | 64% | 69% | 0.533 | -0.105 (-0.212 to +0.001) | 100% | 28% | 3124 | 0 |
| hybrid, no headings | 44% | 75% | 83% | 0.562 | -0.076 (-0.146 to -0.022) | 94% | 56% | 3097 | 5 |
| hybrid, 500-char passages | 47% | 72% | 81% | 0.583 | -0.055 (-0.133 to +0.012) | 89% | 56% | 1772 | 5 |
| hybrid, 2000-char passages | 58% | 83% | 89% | 0.687 | +0.049 (-0.025 to +0.126) | 100% | 67% | 4593 | 4 |
| hybrid, all-MiniLM-L6-v2 | 47% | 81% | 86% | 0.609 | -0.030 (-0.086 to +0.017) | 100% | 61% | 2959 | 3 |
| hybrid, bge query prefix | 50% | 78% | 89% | 0.621 | -0.017 (-0.052 to +0.008) | 100% | 56% | 2961 | 5 |
| hybrid + reranker | 67% | 83% | 89% | 0.719 | +0.080 (-0.032 to +0.193) | 100% | 67% | 3068 | 237 |
| hybrid, 2000-char passages + reranker | 58% | 78% | 86% | 0.670 | +0.031 (-0.108 to +0.163) | 94% | 61% | 4757 | 323 |

Missed in the top 5 by the default:
- Is an app with a built-in updater welcome? (Acceptable-Formulae.md)
- Should I approve a change just to see whether it would work? (BrewTestBot-For-Maintainers.md)
- What should I read before reporting a bug? (Creating-a-Homebrew-Issue.md)
- Can I say my tool is a quicker version of a famous one in its summary? (Description-Guidelines.md)
- What must I call my script so that brew picks it up as a subcommand? (External-Commands.md)
- Can Claude or Cursor install packages for me? (MCP-Server.md)
- I tick every box. Is my program sure to get in? (Package-Acceptance-Policy.md)
- Tab doesn't complete commands in my Mac's default shell. What do I put in my startup file? (Shell-Completion.md)
- Something is broken. Why am I told to refresh twice? (Troubleshooting.md)
