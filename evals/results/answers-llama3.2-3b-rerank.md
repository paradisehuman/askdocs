# llama3.2:3b, with the reranker

- cites a right passage: 41
- cites no right passage: 18
- rightly refused: 12
- wrongly refused: 13
- cites a right passage when search found one: 41 of 59
- answers with a warning: 2
- median seconds per answer: 21

## Can a cask require certificate verification to be disabled?

*cites a right passage* (search found a right passage)

> [1] Acceptable-Casks.md:64
>
> An installer package that requires certificate verification to be disabled is not eligible.

- [1] Acceptable-Casks.md:63-65 (right)

## How do I give a custom reason for no_autobump!?

*cites a right passage* (search found a right passage)

> You can give a custom reason for `no_autobump!` by using a string, for example:
>
> ```ruby
> no_autobump! because: "some unique reason"
> ```
>
> [1][2][3][4]

- [1] Autobump.md:21-35 (right)
- [2] Cask-Cookbook.md:815-828
- [3] Formula-Cookbook.md:790-800
- [4] Autobump.md:11-17

## When are bottles not used?

*cites a right passage* (search found a right passage)

> Bottles are not used when the user requests it (by specifying `--build-from-source`), the formula requests it (with `pour_bottle?`), any options are specified during installation (bottles are all compiled with default options), the bottle is not up to date (e.g. missing or mismatched checksum), or the bottle's `cellar` is neither relocatable nor compatible with the current `HOMEBREW_PREFIX` and `HOMEBREW_CELLAR`. [1]

- [1] Bottles.md:14-22 (right)

## How do I run a command in an environment customised by my Brewfile?

*cites no right passage* (search found a right passage)

> You can run a command in an environment customised by your Brewfile using `brew bundle exec`.


## What does brew test-bot --only-packages-detect report?

*cites no right passage* (search found a right passage)

> It reports added, modified and deleted formulae and casks without installing them. [2][4]

- [2] Manpage.md:4023-4057
- [4] Manpage.md:3983-4021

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

> `csv` [1].

- [1] Cask-Cookbook.md:1291-1293 (right)

## Are MD5 and SHA-1 supported for package integrity verification?

*cites a right passage* (search found a right passage)

> No, MD5 and SHA-1 are not supported for package integrity verification. [1]

- [1] Checksum-Requirements.md:9-23 (right)

## Where do I add the command-not-found block for fish?

*cites a right passage* (search found a right passage)

> You should add the command-not-found block for fish to `~/.config/fish/config.fish` [1].

- [1] Command-Not-Found.md:12-22 (right)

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
> [2]

- [2] Manpage.md:5037-5067 (right)

## Why does the sandbox block helpers that read the macOS login keychain?

*cites no right passage* (search found a right passage)

> The sandbox blocks helpers that read the macOS login keychain to protect unrelated credentials. [2]

- [2] FAQ.md:159-167

## When should a patch have the type :cherry_pick?

*cites a right passage* (search found a right passage)

> A patch should have the type `:cherry_pick` when it selectively applies an upstream commit that is *not* from a strictly newer release line, such as a fix that only exists on a maintenance or release branch. [1]

- [1] Formula-Cookbook.md:661-673 (right)

## What does marking a dependency as :recommended do?

*cites a right passage* (search found a right passage)

> Marking a dependency as `:recommended` generates an implicit `without-foo` option, meaning that the dependency is enabled by default and the user must pass `--without-foo` to disable this dependency. [1]

- [1] Formula-Cookbook.md:188-195 (right)

## How do I declare that a formula fails to build with a certain compiler?

*cites a right passage* (search found a right passage)

> You can declare that a formula fails to build with a certain compiler using the [`fails_with`](/rubydoc/Formula.html#fails_with-class_method) DSL method, specifying the compiler and the build version and cause of failure. For example:
>
> ```ruby
> fails_with :clang do
>   build 211
>   cause "Miscompilation resulting in segfault on queries"
> end
> ```
>
> or
>
> ```ruby
> fails_with :gcc do
>   version "5" # fails with GCC 5.x and earlier
>   cause "Requires C++17 support"
> end
> ```
>
> or
>
> ```ruby
> fails_with gcc: "7" do
>   version "7.1" # fails with GCC 7.0 and 7.1 but not 7.2, or any other major GCC version
>   cause <<-EOS
>     warning: dereferencing type-punned pointer will break strict-aliasing rules
>     Fixed in GCC 7.2, see https://gcc.gnu.org/bugzilla/show_bug.cgi?id=42136
>   EOS
> end
> ```
>
> [1] [2] [3]

- [1] Formula-Cookbook.md:917 (right)
- [2] Formula-Cookbook.md:941
- [3] Formula-Cookbook.md:919-939

## Within how many days must a formal review occur after emergency access is revoked?

*cites no right passage* (search found a right passage)

> A formal review must occur within 7 days after emergency access is revoked. [3]

- [3] Homebrew-Governance.md:205-211

## How often does brew update itself by default?

*cites no right passage* (search found a right passage)

> By default, `brew` updates itself at most once every 24 hours (`HOMEBREW_AUTO_UPDATE_SECS`). [3]

- [3] Manpage.md:4564-4583

## What should a cask maintainer do when only the sha256 changes?

*cites no right passage* (search found a right passage)

> Treat this as a retagged cask and follow the policy below [3].

- [3] Homebrew-homebrew-cask-Maintainer-Guide.md:27-34

## Which label should PRs that target a staging branch have?

*cites a right passage* (search found a right passage)

> The label should be [`staging-branch-pr`](https://github.com/Homebrew/homebrew-core/labels/staging-branch-pr). [1]

- [1] Homebrew-homebrew-core-Maintainer-Guide.md:194-198 (right)

## Where does the installation script install Homebrew on Linux?

*cites no right passage* (search found a right passage)

> The installation script installs Homebrew to `/home/linuxbrew/.linuxbrew` on Linux. [4]

- [4] Homebrew-on-Linux.md:13-15

## How do I add a formula prefix to CMAKE_PREFIX_PATH?

*cites a right passage* (search found a right passage)

> To add a formula prefix to `CMAKE_PREFIX_PATH`, use the formula prefix in the `CMAKE_PREFIX_PATH` variable, like this:
>
> ```sh
> CMAKE_PREFIX_PATH="$(brew --prefix FORMULA)/Cellar:$CMAKE_PREFIX_PATH" cmake -S . -B build
> ```
>
> [1]

- [1] How-to-Build-Software-Outside-Homebrew-with-Homebrew-keg-only-Dependencies.md:61-67 (right)

## Which directory of a tap should casks go in?

*cites a right passage* (search found a right passage)

> According to [1], casks should be placed in a `Casks` directory at the top level of your tap.

- [1] How-to-Create-and-Maintain-a-Tap.md:181-183 (right)

## How do I use a Git mirror for brew update?

*cites no right passage* (search found a right passage)

> To use a Git mirror for `brew update`, set the `HOMEBREW_BREW_GIT_REMOTE` environment variable to the URL of your Git mirror, like this:
>
> ```bash
> export HOMEBREW_BREW_GIT_REMOTE="https://git.example.com/Homebrew-mirrors/brew-mirror"
> ```
>
> [4]

- [4] Tips-and-Tricks.md:257-267

## What should OPAMROOT be set to?

*cites a right passage* (search found a right passage)

> When using opam, set `OPAMROOT` to a directory inside `buildpath`. [1]

- [1] Language-Specific-Formulae.md:452-456 (right)

## Which suffix do GNU licences require?

*cites a right passage* (search found a right passage)

> GNU licences require either the `-only` or the `-or-later` suffix to indicate whether a later version of the licence is allowed [1].

- [1] Licence-Guidelines.md:38-72 (right)

## When are applications for AGM travel expenses solicited?

*cites a right passage* (search found a right passage)

> According to [1], applications for AGM travel expenses are solicited through the private maintainer communication channel yearly, around October.

- [1] Maintainer-Stipends-and-Grants.md:139-141 (right)

## What does HOMEBREW_BUNDLE_DUMP_NO_MAS do?

*cites no right passage* (search found a right passage)

> If set, `brew bundle dump` will not dump Mac App Store dependencies. [2]

- [2] Manpage.md:531-585

## Which file records a formula migrated to another tap?

*cites no right passage* (search found a right passage)

> `tap_migrations.json` [2].

- [2] Homebrew-Security-and-Supply-Chain.md:83-88

## Which file maps old cask names to new ones?

*cites a right passage* (search found a right passage)

> The file `cask_renames.json` maps old cask names to new ones. [1][5]

- [1] Rename-A-Formula.md:32-48 (right)
- [5] Cask-Cookbook.md:1619

## How do I find linked keg-only formulae?

*cites a right passage* (search found a right passage)

> To find linked keg-only formulae, run the following command:
>
> ```sh
> brew info --json=v1 --installed | jq "map(select(.keg_only == true and .linked_keg != null) | .name)"
> ```
>
> [1]

- [1] Querying-Brew.md:55-61 (right)

## Which case should h1 headings use?

*cites a right passage* (search found a right passage)

> Title Case [1]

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

> Whole-tap trust allows Homebrew to load every current and future formula, cask, and external command from that tap. [1]

- [1] Tap-Trust.md:67-69 (right)

## Is an app with a built-in updater welcome?

*cites no right passage* (search did not find a right passage)

> Yes, an app with a built-in updater is welcome. [2]

- [2] FAQ.md:331-335

## Is it fine to drop a feature just because hardly anybody uses it?

*cites a right passage* (search found a right passage)

> According to [3], low usage alone does not establish that removing a command or package is safe.

- [3] Analytics.md:12-16 (right)

## Should I approve a change just to see whether it would work?

*wrongly refused* (search found a right passage)

> I can't find that in these documents.


## Why are programs on my machine hidden while something is compiled?

*cites a right passage* (search found a right passage)

> Homebrew formulae normally build in `superenv`, which filters the user's environment and exposes declared dependencies. This makes builds reproducible and prevents an undeclared program or library on one contributor's machine from silently changing the result. [1]

- [1] Building-Against-Non-Homebrew-Dependencies.md:7-8 (right)

## What goes wrong if libraries were made with different toolchains?

*cites a right passage* (search found a right passage)

> If libraries were made with different toolchains, mixing incompatible C++ runtimes can cause link failures, missing symbols or crashes. [5]

- [5] C++-Standard-Libraries.md:7-8 (right)

## The download's fingerprint doesn't match. What might have happened?

*cites no right passage* (search found a right passage)

> An attacker might have swapped out the tarball on an upstream server after the fact, causing a checksum mismatch. [3]

- [3] Homebrew-homebrew-cask-Maintainer-Guide.md:21-23

## I got Apple's full developer app from the store. Is that enough to compile things?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## I found the same crash in a ticket from years ago. Can I just copy its fix?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## What should I read before reporting a bug?

*cites no right passage* (search did not find a right passage)

> [5] Common-Issues.md:7-11 (Common Issues)
> This page covers recurring Homebrew problems with current, non-destructive diagnostic steps.
> Start with the [Troubleshooting checklist](Troubleshooting.md) and read the full error before changing files or permissions.

- [5] Common-Issues.md:7-11

## The author asked for their program to be taken out. Must that happen?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## Can I say my tool is a quicker version of a famous one in its summary?

*wrongly refused* (search found a right passage)

> I can't find that in these documents.


## Can I buy something for the project and get my money back later?

*wrongly refused* (search found a right passage)

> I can't find that in these documents.


## What must I call my script so that brew picks it up as a subcommand?

*cites no right passage* (search found a right passage)

> To be called as a subcommand, your script must be named `brew-`*`cmdname`* or `brew-`*`cmdname`*`.rb`.


## Can other people on the same computer run the programs I installed?

*wrongly refused* (search found a right passage)

> I can't find that in these documents.


## Who deals with arguments between volunteers?

*cites a right passage* (search found a right passage)

> According to [1], the Lead Maintainer decides on technical disputes between Homebrew maintainers and the Project Leader.

- [1] Homebrew-Leadership-Responsibilities.md:21 (right)

## How do I turn the list of installed software into something Excel can open?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## How is this safer than npm, where authors upload directly?

*cites no right passage* (search found a right passage)

> Homebrew's human review process and dependency cooldowns give maintainers time to catch malicious releases before they reach users, whereas npm allows any package owner to publish changes directly without review. [2]

- [2] Homebrew-Security-and-Supply-Chain.md:24

## How do I install only the serious security fixes?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## How do I show which Macs have old software in Jamf?

*cites a right passage* (search found a right passage)

> To show which Macs have old software in Jamf, you need to:
>
> 1. Deploy `jq` in the baseline and refresh Homebrew metadata in the maintenance policy.
> 2. Add a script as a computer extension attribute named `Homebrew outdated formulae`, with data type **String**.
> 3. Run an inventory update and inspect the device's attribute.
> 4. Create a Smart Computer Group where the attribute is neither `0` nor `unknown`, and a separate group for `unknown`.
>
> [1][2][3]

- [1] Homebrew-and-Jamf-Pro.md:26-40 (right)
- [2] Homebrew-and-Jamf-Pro.md:42-47
- [3] Homebrew-and-Jamf-Pro.md:8-9

## Why can't Intune tell that the package manager is already there?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## Where should my colleagues and I keep our common list of tools?

*cites a right passage* (search found a right passage)

> [1] Choose a repository everyone on the team can read.

- [1] Homebrew-for-Teams.md:18-33 (right)

## Do I have to say that ChatGPT wrote my patch?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## Which hotel did everyone stay at for the yearly get-together?

*cites a right passage* (search found a right passage)

> [1] The Thon Hotel Brussels City Centre.

- [1] How-To-Organise-the-AGM.md:125-127 (right)

## My project needs a different Ruby from everyone else. What should I use?

*cites a right passage* (search found a right passage)

> Use a version manager such as [`rbenv`](https://github.com/rbenv/rbenv) to manage different Ruby versions for your project. [1]
>
> If you need a different Ruby version than the system Ruby, follow the shell configuration shown in `brew info ruby` to ensure its executables and gems take precedence over the system Ruby. [1]
>
> Alternatively, you can use Bundler to record and install project dependencies, and then use a version manager to manage the specific Ruby version required by your project. [4]

- [1] Language-Runtimes-and-Packages.md:130-137 (right)
- [4] Language-Specific-Formulae.md:344-360

## Can Claude or Cursor install packages for me?

*cites a right passage* (search found a right passage)

> Yes, Claude and Cursor can install packages for you using Homebrew's MCP Server. [1]

- [1] MCP-Server.md:7-10 (right)

## Will people be angry if I quit volunteering?

*cites a right passage* (search found a right passage)

> [2] Maintainers-Avoiding-Burnout.md:21-31 (Maintainers: Avoiding Burnout > 2. No guilt about leaving)
>
> All maintainers can stop working on Homebrew at any time without any guilt or explanation...

- [2] Maintainers-Avoiding-Burnout.md:21-31 (right)

## I tick every box. Is my program sure to get in?

*wrongly refused* (search did not find a right passage)

> I can't find that in these documents.


## Why do two builds of the same thing differ when files are compressed?

*cites a right passage* (search found a right passage)

> Because the `gzip` utility records the modification time of the file being compressed, which varies depending on the build time. [1]

- [1] Reproducible-Builds.md:29-38 (right)

## Tab doesn't complete commands in my Mac's default shell. What do I put in my startup file?

*cites no right passage* (search did not find a right passage)

> For Bash or zsh, add the printed handler-loading block to the startup file identified by the command. For fish, add its block to `~/.config/fish/config.fish`. [1]

- [1] Command-Not-Found.md:12-22

## What is the donated money spent on?

*wrongly refused* (search found a right passage)

> I can't find that in these documents.


## Could third-party repositories do harm on my computer?

*cites a right passage* (search found a right passage)

> Yes, third-party repositories can do harm on your computer. Homebrew does not recommend or automatically install from third-party repositories. Only official Homebrew taps and built-in commands are trusted by default. [3]
>
> Before trusting a tap, review its files on GitHub or read them locally as plain text. See [Tap Trust](Tap-Trust.md) for how to trust only what you need.

- [3] Homebrew-Security-and-Supply-Chain.md:78-81 (right)

## Right-clicking a command to see its help shows nothing for software from brew. How do I fix that?

*cites no right passage* (search did not find a right passage)

> To see the help for software from brew, you need to install the formula. Run `brew install <formula-name>`.
>
> [4]

- [4] Command-Not-Found.md:26-36

## Something is broken. Why am I told to refresh twice?

*cites no right passage* (search did not find a right passage)

> You need to refresh metadata and run an initial scan. [4]

- [4] Homebrew-Vulnerability-Management.md:20-25

## Whose wishes win when users and the software's authors disagree?

*cites a right passage* (search found a right passage)

> Homebrew's primary responsibility is to provide a good experience for its users. When we believe Homebrew users' and upstreams' desires are not aligned, we will prioritise Homebrew users of the upstream software. [1]

- [1] Working-with-Homebrew-as-an-Upstream-Project.md:28-31 (right)

## Apple shipped new developer tools. What do we have to change in the code?

*cites a right passage* (search found a right passage)

> Update `OS::Mac::Xcode.latest_version` and `OS::Mac::CLT.latest_clang_version` when the latest Xcode and Command Line Tools release changes, respectively. [2]

- [2] Xcode.md:20-29 (right)

## Why does being stuck on an ancient compiler on the Linux servers cause extra work?

*cites a right passage* (search found a right passage)

> Because formulae that use newer C++ features are more likely to be actively maintained and need newer compilers, and Homebrew maintainers should focus on submitting upstream fixes instead of fixing issues caused by outdated compilers. [1]

- [1] Linux-CI.md:32-34 (right)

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
