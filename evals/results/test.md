36 test questions

| Setting | hit@1 | hit@5 | hit@10 | MRR@10 | MRR vs default (95% CI) | hit@5 shared words | hit@5 paraphrase | chars in top 5 | ms/query |
|---|---|---|---|---|---|---|---|---|---|
| hybrid (default) | 53% | 72% | 78% | 0.609 | - | 100% | 44% | 3260 | 5 |
| vector only | 53% | 69% | 75% | 0.593 | -0.017 (-0.136 to +0.102) | 94% | 44% | 3051 | 4 |
| keyword only (BM25) | 44% | 53% | 61% | 0.491 | -0.118 (-0.221 to -0.024) | 94% | 11% | 3279 | 0 |
| hybrid, no headings | 58% | 69% | 75% | 0.635 | +0.026 (-0.071 to +0.123) | 100% | 39% | 3115 | 4 |
| hybrid, 500-char passages | 47% | 67% | 69% | 0.553 | -0.056 (-0.134 to +0.016) | 94% | 39% | 1832 | 5 |
| hybrid, 2000-char passages | 50% | 72% | 83% | 0.611 | +0.001 (-0.072 to +0.067) | 94% | 50% | 4736 | 4 |
| hybrid, all-MiniLM-L6-v2 | 58% | 75% | 78% | 0.652 | +0.043 (-0.023 to +0.122) | 100% | 50% | 3251 | 3 |
| hybrid, bge query prefix | 56% | 78% | 83% | 0.646 | +0.037 (+0.004 to +0.083) | 100% | 56% | 3259 | 6 |
| hybrid + reranker | 69% | 81% | 83% | 0.745 | +0.135 (+0.037 to +0.241) | 100% | 61% | 3326 | 244 |
| hybrid, 2000-char passages + reranker | 58% | 78% | 86% | 0.674 | +0.064 (-0.059 to +0.186) | 100% | 56% | 5071 | 314 |

Missed in the top 5 by the default:
- I found the same crash in a ticket from years ago. Can I just copy its fix? (Common-Issues-for-Maintainers.md)
- The author asked for their program to be taken out. Must that happen? (Deprecating-Disabling-and-Removing.md)
- How do I turn the list of installed software into something Excel can open? (Homebrew-Inventory-and-SBOM.md)
- How do I install only the serious security fixes? (Homebrew-Vulnerability-Management.md)
- Why can't Intune tell that the package manager is already there? (Homebrew-and-Microsoft-Intune.md)
- Do I have to say that ChatGPT wrote my patch? (How-To-Open-a-Homebrew-Pull-Request.md)
- Will people be angry if I quit volunteering? (Maintainers-Avoiding-Burnout.md)
- What is the donated money spent on? (Sponsoring-Homebrew.md)
- Right-clicking a command to see its help shows nothing for software from brew. How do I fix that? (Tips-and-Tricks.md)
- Whose wishes win when users and the software's authors disagree? (Working-with-Homebrew-as-an-Upstream-Project.md)
