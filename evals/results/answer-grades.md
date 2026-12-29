# Were the answers correct?

Claude read every answer `llama3.2:3b` gave to the 72 questions the documents can answer, and
compared it with the labelled passage. *Refused* means the model said it couldn't find the answer,
even if it added other advice. The answers themselves are in
[answers-llama3.2-3b.md](answers-llama3.2-3b.md) and
[answers-llama3.2-3b-rerank.md](answers-llama3.2-3b-rerank.md).

| Question | Default | `--rerank` |
|---|---|---|
| Can a cask require certificate verification to be disabled? | correct | correct |
| How do I give a custom reason for no_autobump!? | correct | correct |
| When are bottles not used? | correct | correct |
| How do I run a command in an environment customised by my Brewfile? | correct | correct |
| What does brew test-bot --only-packages-detect report? | correct | correct |
| Which URL format is preferred for SourceForge projects? | correct | correct |
| Which method replaces before_comma and after_comma? | correct | correct |
| Are MD5 and SHA-1 supported for package integrity verification? | refused | correct |
| Where do I add the command-not-found block for fish? | correct | correct |
| How do I install the Xcode Command Line Tools? | correct | correct |
| Which fiscal host does Homebrew use? | correct | correct |
| How do I disable automatic brew cleanup only for certain formulae? | correct | correct |
| Why does the sandbox block helpers that read the macOS login keychain? | correct | correct |
| When should a patch have the type :cherry_pick? | correct | correct |
| What does marking a dependency as :recommended do? | refused | correct |
| How do I declare that a formula fails to build with a certain compiler? | correct | correct |
| Within how many days must a formal review occur after emergency access is revoked? | correct | correct |
| How often does brew update itself by default? | correct | correct |
| What should a cask maintainer do when only the sha256 changes? | correct | correct |
| Which label should PRs that target a staging branch have? | correct | correct |
| Where does the installation script install Homebrew on Linux? | correct | correct |
| How do I add a formula prefix to CMAKE_PREFIX_PATH? | correct | wrong: adds a path that is not in the passage |
| Which directory of a tap should casks go in? | correct | correct |
| How do I use a Git mirror for brew update? | correct | correct |
| What should OPAMROOT be set to? | correct | correct |
| Which suffix do GNU licences require? | correct | correct |
| When are applications for AGM travel expenses solicited? | correct | correct |
| What does HOMEBREW_BUNDLE_DUMP_NO_MAS do? | correct | correct |
| Which file records a formula migrated to another tap? | correct | correct |
| Which file maps old cask names to new ones? | correct | correct |
| How do I find linked keg-only formulae? | correct | correct |
| Which case should h1 headings use? | correct | correct |
| What does Sorbet error 7003 mean? | correct | correct |
| What does HOMEBREW_NO_INSTALL_UPGRADE not stop? | wrong: says the opposite of the passage it cites | wrong: says the opposite of the passage it cites |
| Until which macOS version will Rosetta 2 remain available as a general-purpose tool? | correct | correct |
| What does whole-tap trust allow Homebrew to load? | correct | correct |
| Is an app with a built-in updater welcome? | wrong: the policy says such software conflicts with Homebrew | wrong: the policy says such software conflicts with Homebrew |
| Is it fine to drop a feature just because hardly anybody uses it? | wrong: only a citation, no answer | correct |
| Should I approve a change just to see whether it would work? | refused | refused |
| Why are programs on my machine hidden while something is compiled? | wrong: unrelated reason | correct |
| What goes wrong if libraries were made with different toolchains? | correct | correct |
| The download's fingerprint doesn't match. What might have happened? | wrong: unrelated reason | correct |
| I got Apple's full developer app from the store. Is that enough to compile things? | refused | refused |
| I found the same crash in a ticket from years ago. Can I just copy its fix? | refused | refused |
| What should I read before reporting a bug? | wrong: only says to read the error | correct |
| The author asked for their program to be taken out. Must that happen? | refused | refused |
| Can I say my tool is a quicker version of a famous one in its summary? | refused | refused |
| Can I buy something for the project and get my money back later? | correct | refused |
| What must I call my script so that brew picks it up as a subcommand? | wrong: wrong naming rule | correct |
| Can other people on the same computer run the programs I installed? | correct | refused |
| Who deals with arguments between volunteers? | correct | correct |
| How do I turn the list of installed software into something Excel can open? | wrong: command lists SBOM files, not the software inventory | refused |
| How is this safer than npm, where authors upload directly? | correct | correct |
| How do I install only the serious security fixes? | refused | refused |
| How do I show which Macs have old software in Jamf? | correct | correct |
| Why can't Intune tell that the package manager is already there? | refused | refused |
| Where should my colleagues and I keep our common list of tools? | correct | correct |
| Do I have to say that ChatGPT wrote my patch? | refused | refused |
| Which hotel did everyone stay at for the yearly get-together? | correct | correct |
| My project needs a different Ruby from everyone else. What should I use? | correct | correct |
| Can Claude or Cursor install packages for me? | refused | correct |
| Will people be angry if I quit volunteering? | wrong: the docs say there is no guilt in leaving | correct |
| I tick every box. Is my program sure to get in? | refused | refused |
| Why do two builds of the same thing differ when files are compressed? | correct | correct |
| Tab doesn't complete commands in my Mac's default shell. What do I put in my startup file? | refused | wrong: unrelated setup steps |
| What is the donated money spent on? | correct | refused |
| Could third-party repositories do harm on my computer? | correct | correct |
| Right-clicking a command to see its help shows nothing for software from brew. How do I fix that? | wrong: unrelated command | wrong: unrelated command |
| Something is broken. Why am I told to refresh twice? | wrong: made-up reason | wrong: does not answer why |
| Whose wishes win when users and the software's authors disagree? | wrong: answers about documentation style | correct |
| Apple shipped new developer tools. What do we have to change in the code? | correct | correct |
| Why does being stuck on an ancient compiler on the Linux servers cause extra work? | correct | wrong: misses the reason, extra dependencies |
