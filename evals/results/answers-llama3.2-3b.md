# llama3.2:3b, without the reranker

- cites a right passage: 38
- cites no right passage: 21
- rightly refused: 12
- wrongly refused: 13
- cites a right passage when search found one: 38 of 53
- answers with a warning: 2
- median seconds per answer: 21

## Can a cask require certificate verification to be disabled?

*cites a right passage* (search found a right passage)

> [1] According to the passage, an installer package that requires certificate verification to be disabled is not eligible.

- [1] Acceptable-Casks.md:63-65 (right)

## How do I give a custom reason for no_autobump!?

*cites a right passage* (search found a right passage)

> You can give a custom reason for `no_autobump!` by specifying a string, for example:
>
> ```ruby
> no_autobump! because: "some unique reason"
> ```
>
> [1][2][3][5]

- [1] Autobump.md:21-35 (right)
- [2] Cask-Cookbook.md:815-828
- [3] Formula-Cookbook.md:790-800
- [5] Autobump.md:11-17

## When are bottles not used?

*cites a right passage* (search found a right passage)

> Bottles are not used when:
>
> - the user requests it (by specifying `--build-from-source`),
> - the formula requests it (with `pour_bottle?`),
> - any options are specified during installation (bottles are all compiled with default options),
> - the bottle is not up to date (e.g. missing or mismatched checksum),
> - the bottle's `cellar` is neither relocatable nor compatible with the current `HOMEBREW_PREFIX` and `HOMEBREW_CELLAR`. [1]
>
> I can also find this information in [2], which states: If available, bottled binaries will be used by default except under the following conditions: ... [2]
>
> And in [5], which mentions that bottles are not used if a bottle has no attestation or one that does not verify: users cannot install it. [5]

- [1] Bottles.md:14-22 (right)
- [2] FAQ.md:188-197
- [5] Common-Issues-for-Maintainers.md:67-72

## How do I run a command in an environment customised by my Brewfile?

*cites a right passage* (search found a right passage)

> `brew bundle exec` [3].

- [3] Brew-Bundle-and-Brewfile.md:215-245 (right)

## What does brew test-bot --only-packages-detect report?

*cites no right passage* (search found a right passage)

> It reports added, modified and deleted formulae and casks without installing them. [2]

- [2] Manpage.md:3983-4021

## Which URL format is preferred for SourceForge projects?

*cites a right passage* (search found a right passage)

> The preferred URL format for SourceForge projects is:
>
>     https://downloads.sourceforge.net/<project_name>/<filename>.<ext>
>
> [1]

- [1] Cask-Cookbook.md:1226-1234 (right)

## Which method replaces before_comma and after_comma?

*cites a right passage* (search found a right passage)

> The `csv` method replaces `before_comma` and `after_comma`. [1]

- [1] Cask-Cookbook.md:1291-1293 (right)

## Are MD5 and SHA-1 supported for package integrity verification?

*wrongly refused* (search found a right passage)

> I can't find that in these documents.


## Where do I add the command-not-found block for fish?

*cites no right passage* (search found a right passage)

> You should add the command-not-found block for fish to `~/.config/fish/config.fish`. [3]

- [3] Shell-Completion.md:64-76

## How do I install the Xcode Command Line Tools?

*cites a right passage* (search found a right passage)

> You can install the Xcode Command Line Tools with the command:
>
> ```sh
> xcode-select --install
> ```
>
> [1]

- [1] Common-Issues.md:17-25 (right)

## Which fiscal host does Homebrew use?

*cites a right passage* (search found a right passage)

> Homebrew uses Open Source Collective as its fiscal host. [1]

- [1] Expense-and-Reimbursement-Policy.md:7-14 (right)

## How do I disable automatic brew cleanup only for certain formulae?

*cites a right passage* (search found a right passage)

> To disable automatic `brew cleanup` only for formulae `foo` and `bar`, use:
>
> ```sh
> export HOMEBREW_NO_CLEANUP_FORMULAE=foo,bar
> ```
>
> [4]

- [4] Manpage.md:5037-5067 (right)

## Why does the sandbox block helpers that read the macOS login keychain?

*cites no right passage* (search found a right passage)

> The sandbox blocks helpers that read the macOS login keychain to protect unrelated credentials. [2]

- [2] FAQ.md:159-167

## When should a patch have the type :cherry_pick?

*cites a right passage* (search found a right passage)

> A patch should have the type :cherry_pick when it selectively applies an upstream commit that is not from a strictly newer release line, such as a fix that only exists on a maintenance or release branch.
>
> [1]

- [1] Formula-Cookbook.md:661-673 (right)

## What does marking a dependency as :recommended do?

*wrongly refused* (search found a right passage)

> I can't find that in these documents.


## How do I declare that a formula fails to build with a certain compiler?

*cites no right passage* (search found a right passage)

> You can declare that a formula fails to build with a certain compiler using the [`fails_with`](/rubydoc/Formula.html#fails_with-class_method) DSL method, as shown in [3].

- [3] Formula-Cookbook.md:919-939

## Within how many days must a formal review occur after emergency access is revoked?

*cites a right passage* (search found a right passage)

> According to [1], a formal review must occur within 7 days after emergency access is revoked.

- [1] Homebrew-Governance.md:212-217 (right)

## How often does brew update itself by default?

*cites a right passage* (search found a right passage)

> According to [4], Homebrew updates itself at most once every 24 hours (`HOMEBREW_AUTO_UPDATE_SECS`).

- [4] FAQ.md:175-180 (right)

## What should a cask maintainer do when only the sha256 changes?

*cites no right passage* (search found a right passage)

> Treat this as a retagged cask and follow the policy below. [2]

- [2] Homebrew-homebrew-cask-Maintainer-Guide.md:21-23

## Which label should PRs that target a staging branch have?

*cites a right passage* (search found a right passage)

> The label should be [`staging-branch-pr`](https://github.com/Homebrew/homebrew-core/labels/staging-branch-pr). [2]

- [2] Homebrew-homebrew-core-Maintainer-Guide.md:194-198 (right)

## Where does the installation script install Homebrew on Linux?

*cites no right passage* (search found a right passage)

> The installation script installs Homebrew to `/home/linuxbrew/.linuxbrew` on Linux. [3]

- [3] Homebrew-on-Linux.md:13-15

## How do I add a formula prefix to CMAKE_PREFIX_PATH?

*cites a right passage* (search found a right passage)

> Add the formula prefix to `CMAKE_PREFIX_PATH` when a CMake project uses package configuration or Common Package Specification files:
>
> ```sh
> CMAKE_PREFIX_PATH="$(brew --prefix openssl@3)" cmake -S . -B build
> ```
>
> [1]

- [1] How-to-Build-Software-Outside-Homebrew-with-Homebrew-keg-only-Dependencies.md:61-67 (right)

## Which directory of a tap should casks go in?

*cites a right passage* (search found a right passage)

> According to [1], casks should be placed in a `Casks` directory at the top level of the tap.

- [1] How-to-Create-and-Maintain-a-Tap.md:181-183 (right)

## How do I use a Git mirror for brew update?

*cites a right passage* (search found a right passage)

> To use a Git mirror for `brew update`, set `HOMEBREW_BREW_GIT_REMOTE` and/or `HOMEBREW_CORE_GIT_REMOTE` in your shell environment with the script provided in the Installation guide [1].

- [1] Installation.md:141-157 (right)

## What should OPAMROOT be set to?

*cites a right passage* (search found a right passage)

> When using opam, set `OPAMROOT` to a directory inside `buildpath`. [1]

- [1] Language-Specific-Formulae.md:452-456 (right)

## Which suffix do GNU licences require?

*cites no right passage* (search found a right passage)

> GNU licences require either the `-only` or the `-or-later` suffix to indicate whether a later version of the licence is allowed. [2]

- [2] Licence-Guidelines.md:87-97

## When are applications for AGM travel expenses solicited?

*cites a right passage* (search found a right passage)

> The Lead Maintainers will typically solicit applications through the private maintainer communication channel yearly, around October. [2]

- [2] Maintainer-Stipends-and-Grants.md:139-141 (right)

## What does HOMEBREW_BUNDLE_DUMP_NO_MAS do?

*cites a right passage* (search found a right passage)

> If set, `brew bundle dump` will not dump Mac App Store dependencies. [1]

- [1] Manpage.md:4688-4726 (right)

## Which file records a formula migrated to another tap?

*cites no right passage* (search found a right passage)

> `tap_migrations.json` [2].

- [2] Homebrew-Security-and-Supply-Chain.md:83-88

## Which file maps old cask names to new ones?

*cites a right passage* (search found a right passage)

> `cask_renames.json` [1][5].

- [1] Rename-A-Formula.md:32-48 (right)
- [5] Rename-A-Formula.md:7-8

## How do I find linked keg-only formulae?

*cites a right passage* (search found a right passage)

> To find the names of linked keg-only formulae, use the following command:
>
> ```sh
> brew info --json=v1 --installed | jq "map(select(.keg_only == true and .linked_keg != null) | .name)"
> ```
>
> [1]

- [1] Querying-Brew.md:55-61 (right)

## Which case should h1 headings use?

*cites a right passage* (search found a right passage)

> Title Case [1].

- [1] Prose-Style-Guidelines.md:50-59 (right)

## What does Sorbet error 7003 mean?

*cites a right passage* (search found a right passage)

> Sorbet error 7003 means "Method does not exist." [1]

- [1] Typechecking.md:69-71 (right)

## What does HOMEBREW_NO_INSTALL_UPGRADE not stop?

*cites a right passage* (search found a right passage)

> It stops `brew upgrade`. [1]

- [1] Versions.md:87-97 (right)

## Until which macOS version will Rosetta 2 remain available as a general-purpose tool?

*cites a right passage* (search found a right passage)

> Rosetta 2 will remain available as a general-purpose tool through macOS 27. [1][2]

- [1] Support-Tiers.md:177-179 (right)
- [2] Acceptable-Casks.md:37-40

## What does whole-tap trust allow Homebrew to load?

*cites a right passage* (search found a right passage)

> Whole-tap trust allows Homebrew to load every current and future formula, cask and external command from that tap. [1]

- [1] Tap-Trust.md:67-69 (right)

## Is an app with a built-in updater welcome?

*cites no right passage* (search did not find a right passage)

> Yes, an app with a built-in updater is welcome. [2]

- [2] FAQ.md:331-335

## Is it fine to drop a feature just because hardly anybody uses it?

*cites a right passage* (search found a right passage)

> [2]

- [2] Analytics.md:12-16 (right)

## Should I approve a change just to see whether it would work?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.
>
> However, according to [2], the default option should be to approve, with or without comments.

- [2] Maintainer-Guidelines.md:42-49

## Why are programs on my machine hidden while something is compiled?

*cites no right passage* (search found a right passage)

> According to passage [2], programs are hidden because of the Ruby logic, which is specific to certain platforms (macOS and Linux). This is indicated by the lines `brew "gnupg" if OS.mac?` and `brew "glibc" if OS.linux?`. [2]

- [2] Brew-Bundle-and-Brewfile.md:347-364

## What goes wrong if libraries were made with different toolchains?

*cites a right passage* (search found a right passage)

> If libraries were made with different toolchains, it can cause link failures, missing symbols, or crashes. [1]

- [1] C++-Standard-Libraries.md:7-8 (right)

## The download's fingerprint doesn't match. What might have happened?

*cites no right passage* (search found a right passage)

> The download's fingerprint might not match because the actual source URL of the file is obscured by the web browser. You can try using the `mdls` command to find the actual source URL of the file by running `mdls -name kMDItemWhereFroms '<file>'`. [5]

- [5] Cask-Cookbook.md:1194-1200

## I got Apple's full developer app from the store. Is that enough to compile things?

*wrongly refused* (search found a right passage)

> I can't find that in these documents.


## I found the same crash in a ticket from years ago. Can I just copy its fix?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## What should I read before reporting a bug?

*cites no right passage* (search did not find a right passage)

> Read the full error before changing files or permissions, as stated in [1].

- [1] Common-Issues.md:7-11

## The author asked for their program to be taken out. Must that happen?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## Can I say my tool is a quicker version of a famous one in its summary?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## Can I buy something for the project and get my money back later?

*cites a right passage* (search found a right passage)

> No, you should not buy something for the project expecting reimbursement later. Homebrew only occasionally reimburses costs paid by individual maintainers. [3]

- [3] Expense-and-Reimbursement-Policy.md:7-14 (right)

## What must I call my script so that brew picks it up as a subcommand?

*cites no right passage* (search did not find a right passage)

> To make your script a subcommand, you must call it with the same name as the command, and prefix it with `brew`. For example, if your script is named `bootstrap`, you would run `brew bootstrap`.
>
> [1]

- [1] Homebrew-for-Teams.md:58-81

## Can other people on the same computer run the programs I installed?

*cites a right passage* (search found a right passage)

> [1] states that "Other accounts can read and execute installed software when filesystem permissions allow it." This means that if the installed software is not restricted to a specific user, others on the same computer can run it.
>
> [2] does not provide a direct answer, but it mentions that "An already-root process can switch users even when sudo is disabled or unavailable, using the same fallback as `as-brew-user`." This implies that if you run Homebrew as the console user, you can switch to another user, but it doesn't explicitly state that others on the same computer can run the programs you installed.
>
> However, [1] provides a more direct answer: "Avoid having independent users manage the same installation concurrently." This suggests that if you have multiple users on the same computer, you should not have them manage the same installation concurrently, which implies that others on the same computer can run the programs you installed.
>
> So, while [2] doesn't provide a direct answer, [1] does.

- [1] Homebrew-for-Mac-Admins.md:22-24 (right)
- [2] Installation.md:126-137

## Who deals with arguments between volunteers?

*cites a right passage* (search found a right passage)

> Maintainers should handle interpersonal issues privately in Slack, ideally with moderation. [1]
>
> However, if the issue is related to the operation of Homebrew, the Project Leader is responsible for resolving disputes. [5]
>
> But if the issue is between maintainers, the Project Leader should decide on technical disputes between Homebrew maintainers and the Project Leader. [3]

- [1] Maintainer-Guidelines.md:118
- [5] Homebrew-Leadership-Responsibilities.md:9-13 (right)
- [3] Homebrew-Leadership-Responsibilities.md:21 (right)

## How do I turn the list of installed software into something Excel can open?

*cites no right passage* (search did not find a right passage)

> To turn the list of installed software into something Excel can open, you would need to format it as a tab-separated values (TSV) file.
>
> You can use the following command to create a TSV file:
>
> ```sh
> jq -r '.formulae[] | .full_name as $name | .installed[] | [$name, .version, (.sbom // "missing")] | @tsv' homebrew-inventory.json > homebrew-sboms.tsv
> ```
>
> This command will create a file named `homebrew-sboms.tsv` in the current directory, which you can then import into Excel.


## How is this safer than npm, where authors upload directly?

*cites no right passage* (search found a right passage)

> Homebrew's human review process and cooldowns on riskier ecosystems give maintainers time to catch malicious releases before they reach users, which is safer than npm where authors upload directly without review. [4]

- [4] Homebrew-Security-and-Supply-Chain.md:55-57

## How do I install only the serious security fixes?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## How do I show which Macs have old software in Jamf?

*cites a right passage* (search found a right passage)

> To show which Macs have old software in Jamf, follow these steps:
>
> 1. Deploy `jq` in the baseline and refresh Homebrew metadata in the maintenance policy (as in [2] [1]).
> 2. Add a script computer extension attribute named `Homebrew outdated formulae`, with data type **String** (as in [2] [1]).
> 3. Run an inventory update and inspect the device's attribute (as in [3] [1]).
> 4. Create a Smart Computer Group where the attribute is neither `0` nor `unknown`, and a separate group for `unknown` (as in [3] [1]).
> 5. Check last inventory time to distinguish current results from stale devices.
>
> Passage: [2] [1][3]

- [2] Homebrew-and-Jamf-Pro.md:26-40 (right)
- [1] Homebrew-and-Jamf-Pro.md:8-9
- [3] Homebrew-and-Jamf-Pro.md:42-47

## Why can't Intune tell that the package manager is already there?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## Where should my colleagues and I keep our common list of tools?

*cites no right passage* (search found a right passage)

> A shared Brewfile gives a team one reviewed list of tools and repeatable setup instructions for using Homebrew at work. Keep it in Git, review changes through pull requests and have colleagues apply the agreed configuration to their own machines. [2]

- [2] Homebrew-for-Teams.md:8-14

## Do I have to say that ChatGPT wrote my patch?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## Which hotel did everyone stay at for the yearly get-together?

*cites a right passage* (search found a right passage)

> [1] The Thon Hotel Brussels City Centre was used in the past.

- [1] How-To-Organise-the-AGM.md:125-127 (right)

## My project needs a different Ruby from everyone else. What should I use?

*cites a right passage* (search found a right passage)

> Use a version manager such as [`rbenv`](https://github.com/rbenv/rbenv) when a project requires its own Ruby version or gem set. [1]

- [1] Language-Runtimes-and-Packages.md:130-137 (right)

## Can Claude or Cursor install packages for me?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## Will people be angry if I quit volunteering?

*cites no right passage* (search did not find a right passage)

> It's possible that some users might be disappointed or even angry if you quit volunteering, but it's unlikely that it would be a priority over the burnout of maintainers, as stated in [3].

- [3] Maintainers-Avoiding-Burnout.md:35-41

## I tick every box. Is my program sure to get in?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## Why do two builds of the same thing differ when files are compressed?

*cites a right passage* (search found a right passage)

> Because the `gzip` utility records the modification time of the file being compressed, which can vary depending on the build time. This results in non-reproducible outputs. [1]

- [1] Reproducible-Builds.md:29-38 (right)

## Tab doesn't complete commands in my Mac's default shell. What do I put in my startup file?

*wrongly refused* (search did not find a right passage)

> To enable tab completion in your default shell, add the following line to your shell's startup file:
>
> ```sh
> brew completions link
> ```
>
> This command links the Homebrew completions to your shell. [4]
>
> Alternatively, you can also run `brew completions link` in an interactive Bash, fish or zsh session to print the setup instructions for that shell, and then add the printed handler-loading block to the startup file. [1]
>
> I can't find that in these documents.

- [4] Shell-Completion.md:7-18
- [1] Command-Not-Found.md:12-22

## What is the donated money spent on?

*cites no right passage* (search did not find a right passage)

> The donated money is spent on supporting both day-to-day maintenance and improvements to Homebrew's reliability, security, and performance. [4]

- [4] Sponsoring-Homebrew.md:25-26

## Could third-party repositories do harm on my computer?

*cites a right passage* (search found a right passage)

> Yes, third-party repositories can do harm on your computer. Homebrew does not trust third-party repositories by default, and installing from them can lead to security issues. [1][2]
>
> Additionally, packages installed from third-party taps outside the Homebrew GitHub organisation are unsupported by default, which means you may not get help if something goes wrong. [5]
>
> It's recommended to only use official Homebrew taps and built-in commands, and to review files from third-party taps before trusting them. [1]

- [1] Homebrew-Security-and-Supply-Chain.md:78-81 (right)
- [2] Homebrew-Security-and-Supply-Chain.md:89-90
- [5] Support-Tiers.md:139-143

## Right-clicking a command to see its help shows nothing for software from brew. How do I fix that?

*cites no right passage* (search did not find a right passage)

> Run `brew command-not-found-init` in an interactive Bash, fish, or zsh session to print the setup instructions for that shell, and add the printed handler-loading block to the startup file identified by the command.


## Something is broken. Why am I told to refresh twice?

*cites no right passage* (search did not find a right passage)

> You're told to refresh twice because the first refresh may not update the metadata correctly, and the second refresh ensures that the metadata is up-to-date. [2]

- [2] Homebrew-Vulnerability-Management.md:20-25

## Whose wishes win when users and the software's authors disagree?

*cites no right passage* (search did not find a right passage)

> Users take precedence over maintainers, except in specifically maintainer-focused documents. [3]

- [3] Prose-Style-Guidelines.md:16-24

## Apple shipped new developer tools. What do we have to change in the code?

*cites a right passage* (search found a right passage)

> You need to update `OS::Mac::Xcode.latest_version` and `OS::Mac::CLT.latest_clang_version` when the latest Xcode and Command Line Tools release changes, respectively. [2]

- [2] Xcode.md:20-29 (right)

## Why does being stuck on an ancient compiler on the Linux servers cause extra work?

*cites a right passage* (search found a right passage)

> Because the formula's dependents will also acquire a dependency on the newer Homebrew GCC, which creates a maintenance burden for Homebrew maintainers. [3]

- [3] Linux-CI.md:32-34 (right)

## How do I install Homebrew on Windows without WSL?

*rightly refused*

> I can't find that in these documents.


## What is the monthly price of Homebrew Pro?

*rightly refused*

> I can't find that in these documents.


## How do I publish a crate to crates.io?

*rightly refused*

> I can't find that in these documents.


## Who won the 2022 World Cup?

*rightly refused*

> I can't find that in these documents.


## How do I configure Nix flakes for a development shell?

*rightly refused*

> I can't find that in these documents.


## What is the maximum file size for a GitHub Actions artifact?

*rightly refused*

> I can't find that in these documents.


## How do I set up a Kubernetes ingress controller?

*rightly refused*

> I can't find that in these documents.


## What phone number do I call for Homebrew support?

*rightly refused*

> I can't find that in these documents.


## How do I roll back a failed apt upgrade on Debian?

*rightly refused*

> I can't find that in these documents.


## Which Homebrew version added support for the Commodore 64?

*rightly refused*

> I can't find that in these documents.


## How do I write a Dockerfile health check?

*rightly refused*

> I can't find that in these documents.


## What is the boiling point of ethanol?

*rightly refused*

> I can't find that in these documents.
