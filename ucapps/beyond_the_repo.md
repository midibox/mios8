<!-- HEADER 3 Beyond the Repo -->

# Beyond the Repo

MIOS32 is open source, and more and more MIDIbox users are going beyond the official <a href="https://github.com/midibox/mios32" target="_blank">mios32 repository</a>: they extend existing applications such as [MIDIbox SEQ V4](midibox_seq.html) or [MIDIbox NG](midibox_ng.html), add features to drivers and tools, or write completely new applications for the MIOS32 core modules.

Some of these enhancements arrive as pull requests. They are interesting, but I'm not always able to review and integrate them into the official repository in a timely manner. In the meantime this page collects them, together with forks and applications which live in the repositories of their authors. So you can find them, try them out, and give feedback to their authors.

The page lists:
- **Pull requests** to the official mios32 repository which haven't been merged (yet). They stay open on GitHub.
- **Forks** of the mios32 repository with modified applications.
- **New applications** which have been written from scratch for MIOS32. They can live in separate repositories and don't need to be a fork of the mios32 repository.
- **Tools and drivers**: changes to MIOS32 modules, drivers or [MIOS Studio](mios_studio.html).

**Please note:** the entries are selected by me, but they are **not tested** by me. Each project is maintained by its author, who is also the first contact for questions and bug reports. Please use the issue tracker of the project, or the <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum</a>. The description, the supported hardware and the status are given as stated by the author.

<!-- TOC -->

## How up to date is this list?

<p class="note"><b>This list is only updated sporadically</b>, whenever I look into new pull requests and issues. The latest information can be found on GitHub: all <a href="https://github.com/midibox/mios32/pulls" target="_blank">pull requests</a> and <a href="https://github.com/midibox/mios32/issues" target="_blank">issues</a> of the mios32 repository. New to GitHub? See <a href="#new-to-github">below</a>.</p>

## Pull Requests into mios32 Repository

<!-- TABLE projects bold=0 inner=3 -->
! Change | Status | Description
**MIDIbox SEQ V4+ Emulator for macOS**<br>by [virtuawise](https://github.com/virtuawise) | <a class="status" href="https://github.com/midibox/mios32/pull/16" target="_blank" title="Pull request #16 on GitHub">Open Pull Request</a> | The unmodified MIDIbox SEQ V4+ firmware and the MIOS32 common code, built as a command line program for macOS, plus a virtual front panel (Wilba layout: 2x40 LCDs, GP encoders and buttons, LEDs) in the browser. It allows to try the sequencer without hardware, and to test firmware changes without flashing a core. The front panel also works with a real MIDIbox SEQ over USB MIDI.
  Based on: MIDIbox SEQ V4+
  Hardware: none (macOS); the virtual front panel also controls a real SEQ
  Kind: pull request, branch `emulator` of virtuawise/mios32
  Updated: 2026-11-25
**Mackie C4 support for MIDIbox NG**<br>by [mstr0bl](https://github.com/mstr0bl) | <a class="status" href="https://github.com/midibox/mios32/pull/10" target="_blank" title="Pull request #10 on GitHub">Open Pull Request</a> | Enhanced MIDIbox NG features for the optimized use of a Mackie C4 controller ("macdis" and "c4enc" modifications), with an example configuration (mackiec4.ngc/.ngr).
  Based on: MIDIbox NG
  Hardware: MIDIbox NG core module, Mackie C4 controller
  Kind: pull request, branch `master` of mstr0bl/mios32
  Updated: 2020-10-13
**Track randomizer starts at C-3**<br>by [jaktoniejaktak](https://github.com/jaktoniejaktak) | <a class="status" href="https://github.com/midibox/mios32/pull/14" target="_blank" title="Pull request #14 on GitHub">Open Pull Request</a> | Small change in the track randomizer of MIDIbox SEQ V4: random notes start at the root note C-3 instead of E-3.
  Based on: MIDIbox SEQ V4 (`seq_ui_trkrnd.c`)
  Hardware: all MIDIbox SEQ V4 variants
  Kind: pull request, branch `master` of jaktoniejaktak/mios32
  Updated: 2021-10-17
**Debouncing for detented encoders**<br>by [batguitars](https://github.com/batguitars) | <a class="status" href="https://github.com/midibox/mios32/pull/17" target="_blank" title="Pull request #17 on GitHub">Open Pull Request</a> | Contact bounce on detented encoders can make a value move twice, or step back when the encoder leaves a detent. This change of the MIOS32 encoder driver ignores such bounces.
  Based on: MIOS32_ENC (`mios32/common/mios32_enc.c`)
  Hardware: all MIOS32 core modules, detented encoders
  Kind: pull request, branch `fix/enc-detent-bounce` of batguitars/mios32
  Updated: 2026-12-07
**MIOS Studio Linux build**<br>by [batguitars](https://github.com/batguitars) | <a class="status merged" href="https://github.com/midibox/mios32/pull/18" target="_blank" title="Pull request #18 on GitHub">Merged</a> | Adds two JUCE wrapper files which are missing for the Linux build of MIOS Studio (JUCE 7.0.7). Built and started on Debian 13 (arm64) by the author. Now part of the official repository.
  Based on: MIOS Studio
  Hardware: Linux computer
  Kind: pull request, branch `fix/mios-studio-linux-build` of batguitars/mios32
  Updated: 2026-12-21
<!-- /TABLE -->

## Separate Repositories

Forks of the mios32 repository and new applications which live in the repositories of their authors.

<!-- TABLE projects bold=0 -->
! Project | Description
<i>No entries yet</i> | <i>We are waiting for the first contribution to get listed!</i>
<!-- /TABLE -->

## New to GitHub?

[GitHub](https://github.com) is the website where the source code of MIOS32 and of most projects on this page is kept. The most important terms:

- **Repository:** a project folder with all files and their history, e.g. the [mios32 repository](https://github.com/midibox/mios32).
- **Fork:** your own copy of a repository, in which you can change things without affecting the original.
- **Branch:** a line of changes within a repository. A fork can have several branches, e.g. one for each new feature.
- **Pull request:** a proposal to take the changes of a branch into the original repository. "Open" means that it is waiting for a review, "merged" means that the changes have been taken over.
- **Issue:** a message in a repository: a question, a bug report, or a request such as "please list my project". Everybody can read it and answer. To write one you only need a free GitHub account.

You don't need to know git to try out a pull request or a fork: open the repository of the author (see "Kind" in the table), select the branch, and download it with **Code -> Download ZIP**. Then build it like the official applications.

Newbie friendly guides from GitHub (in English):

- [About GitHub and Git](https://docs.github.com/en/get-started/start-your-journey/about-github-and-git)
- [Creating an account on GitHub](https://docs.github.com/en/get-started/start-your-journey/creating-an-account-on-github)
- [Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world): first steps with a repository, a branch and a pull request
- [About issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/about-issues)
- [About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
- [Contributing to a project](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project): fork a repository, change it and create a pull request
- [Introduction to GitHub](https://github.com/skills/introduction-to-github): interactive course of GitHub Skills

**Scared of git and GitHub?** You don't have to learn the commands yourself: AI coding assistants such as Claude Code or GitHub Copilot already know how to work with git and GitHub. Just ask them in your own words, for example "download the branch fix/enc-detent-bounce of batguitars/mios32 and build MIDIbox SEQ V4", "create a fork of midibox/mios32 with my changes and open a pull request" or "open an issue in midibox/mios32 to get my project listed on Beyond the Repo". Let the assistant explain each step, and read what will be published before you confirm: you remain the author of your pull request or issue.

Guides for these assistants:

- Claude Code: [Quickstart](https://code.claude.com/docs/en/quickstart) and [Common workflows](https://code.claude.com/docs/en/common-workflows) (also: creating pull requests)
- GitHub Copilot: [About GitHub Copilot](https://docs.github.com/en/copilot/get-started/about-github-copilot) and [Quickstart for GitHub Copilot on GitHub.com](https://docs.github.com/en/copilot/get-started/quickstart-for-using-github-copilot-on-github-com)

## Fork or Separate Repository?

Both ways are welcome. The main difference is who maintains the code in the future:

<div class="arch">
<svg viewBox="0 0 960 392" width="960" height="392" role="img" aria-labelledby="fork-title fork-desc" xmlns="http://www.w3.org/2000/svg">
<title id="fork-title">Fork or separate repository</title>
<desc id="fork-desc">Three cases. Fork with a pull request: you fork midibox/mios32, the change comes back by a pull request and is merged, TK maintains it. Fork kept unmerged: you fork midibox/mios32 and take over new versions of the official code yourself, you maintain it. Separate repository: your own repository contains only the application and uses your clone of midibox/mios32 via MIOS32_PATH, you maintain it.</desc>
<rect x="0" y="0" width="300" height="392" rx="8" class="band"/>
<rect x="0" y="0" width="6" height="392" rx="3" fill="#1d7a4c"/>
<text x="20" y="30" class="t">Fork with a pull request</text>
<text x="20" y="50" class="d">the change goes into the official code</text>
<rect x="40" y="74" width="220" height="50" rx="5" class="chip s" stroke="#1d7a4c"/>
<text x="150" y="95" class="c b" text-anchor="middle">midibox/mios32</text>
<text x="150" y="113" class="d" text-anchor="middle">official repository</text>
<rect x="40" y="198" width="220" height="50" rx="5" class="chip s" stroke="#1d7a4c"/>
<text x="150" y="219" class="c b" text-anchor="middle">you/mios32</text>
<text x="150" y="237" class="d" text-anchor="middle">your fork with the change</text>
<line x1="80" y1="124" x2="80" y2="188" stroke="#1d7a4c" stroke-width="2.5"/>
<path d="M73,186 L80,197 L87,186 Z" fill="#1d7a4c"/>
<text x="90" y="166" class="a">fork</text>
<line x1="220" y1="198" x2="220" y2="134" stroke="#1d7a4c" stroke-width="2.5"/>
<path d="M213,136 L220,125 L227,136 Z" fill="#1d7a4c"/>
<text x="210" y="158" class="a" text-anchor="end">pull request</text>
<text x="210" y="174" class="a" text-anchor="end">merged</text>
<rect x="20" y="280" width="260" height="56" rx="6" class="sub"/>
<text x="150" y="304" class="b" text-anchor="middle" fill="#1d7a4c" style="fill:#1d7a4c">Maintained by TK</text>
<text x="150" y="323" class="d" text-anchor="middle">part of the official code</text>
<text x="150" y="360" class="a" text-anchor="middle">LISTED IN THE TABLE</text>
<text x="150" y="378" class="d" text-anchor="middle">Pull Requests into mios32 Repository</text>
<rect x="330" y="0" width="300" height="392" rx="8" class="band"/>
<rect x="330" y="0" width="6" height="392" rx="3" fill="#a5793a"/>
<text x="350" y="30" class="t">Fork kept unmerged</text>
<text x="350" y="50" class="d">the change stays in the fork</text>
<rect x="370" y="74" width="220" height="50" rx="5" class="chip s" stroke="#a5793a"/>
<text x="480" y="95" class="c b" text-anchor="middle">midibox/mios32</text>
<text x="480" y="113" class="d" text-anchor="middle">official repository</text>
<rect x="370" y="198" width="220" height="50" rx="5" class="chip s" stroke="#a5793a"/>
<text x="480" y="219" class="c b" text-anchor="middle">you/mios32</text>
<text x="480" y="237" class="d" text-anchor="middle">your fork with the change</text>
<line x1="410" y1="124" x2="410" y2="188" stroke="#a5793a" stroke-width="2.5"/>
<path d="M403,186 L410,197 L417,186 Z" fill="#a5793a"/>
<text x="420" y="166" class="a">fork</text>
<line x1="550" y1="124" x2="550" y2="188" stroke="#a5793a" stroke-width="2.5" stroke-dasharray="5 4"/>
<path d="M543,186 L550,197 L557,186 Z" fill="#a5793a"/>
<text x="540" y="158" class="a" text-anchor="end">new versions</text>
<text x="540" y="174" class="a" text-anchor="end">taken over</text>
<rect x="350" y="280" width="260" height="56" rx="6" class="sub"/>
<text x="480" y="304" class="b" text-anchor="middle" fill="#a5793a" style="fill:#a5793a">Maintained by you</text>
<text x="480" y="323" class="d" text-anchor="middle">TK doesn&#39;t take over</text>
<text x="480" y="360" class="a" text-anchor="middle">LISTED IN THE TABLE</text>
<text x="480" y="378" class="d" text-anchor="middle">Separate Repositories</text>
<rect x="660" y="0" width="300" height="392" rx="8" class="band"/>
<rect x="660" y="0" width="6" height="392" rx="3" fill="#8a5cb8"/>
<text x="680" y="30" class="t">Separate repository</text>
<text x="680" y="50" class="d">a new application or tool</text>
<rect x="700" y="74" width="220" height="50" rx="5" class="chip s" stroke="#8a5cb8"/>
<text x="810" y="95" class="c b" text-anchor="middle">you/my-app</text>
<text x="810" y="113" class="d" text-anchor="middle">your own repository</text>
<rect x="700" y="198" width="220" height="50" rx="5" class="chip s" stroke="#8a5cb8"/>
<text x="810" y="219" class="c b" text-anchor="middle">midibox/mios32</text>
<text x="810" y="237" class="d" text-anchor="middle">your clone of the official one</text>
<line x1="810" y1="124" x2="810" y2="188" stroke="#8a5cb8" stroke-width="2.5" stroke-dasharray="5 4"/>
<path d="M803,186 L810,197 L817,186 Z" fill="#8a5cb8"/>
<text x="822" y="166" class="c">MIOS32_PATH</text>
<rect x="680" y="280" width="260" height="56" rx="6" class="sub"/>
<text x="810" y="304" class="b" text-anchor="middle" fill="#8a5cb8" style="fill:#8a5cb8">Maintained by you</text>
<text x="810" y="323" class="d" text-anchor="middle">ownership stays with you</text>
<text x="810" y="360" class="a" text-anchor="middle">LISTED IN THE TABLE</text>
<text x="810" y="378" class="d" text-anchor="middle">Separate Repositories</text>
</svg>
</div>

- **Fork with a pull request:** the major intention behind a fork is to get a change into the master branch of the mios32 repository. Once the pull request has been merged, I (TK) take over: the change becomes part of the official code, and I'm responsible for maintaining it in the future, e.g. when other parts of MIOS32 or the toolchain change. This is the right way for bug fixes and for enhancements which are useful for many users.
- **Fork which is kept unmerged:** a fork can also stay separate from the official code, without a pull request, or with a pull request which won't be merged. Then I don't take over, and the contributor is responsible for the maintenance, e.g. for taking over new versions of the official code into the fork. This fits modifications for special hardware or special use cases, and experiments.
- **Separate repository:** a dedicated repository is a good way to keep ownership and maintenance at the contributor's side: you decide about the features and releases, and you are the contact for your users. This fits new applications and tools which have been written from scratch. The repository only needs to contain your application; MIOS32 itself is taken from your clone of the official repository via the environment variable MIOS32_PATH, as described in [The MIOS32 Repository](mios32_c.html#repository).

Forks which are kept unmerged and separate repositories are listed in the table "Separate Repositories".

## How to get listed

Did you extend a MIOS32 application, or write a new one? Open a <a href="https://github.com/midibox/mios32/issues/new?title=Beyond%20the%20Repo%3A%20" target="_blank">new issue</a> in the mios32 repository, copy the following lines into your message and fill them out:

```
Project name:
Link:          (repository, branch or pull request)
Kind:          (pull request into mios32 / separate repository)
Based on:      (official application or module, or "from scratch")
Hardware:      (supported core modules and required hardware)
Status:        (experimental / works for me / used in live setups)
Description:   (two or three sentences: what does it do, and why is it useful?)

- [ ] The project is publicly available and has a README.md which explains how to build and use it.
- [ ] I respect the license of the code my project is based on.
```

Your project should be publicly available on GitHub (or a similar service), and come with a short README.md which explains how to build and use it. Please respect the license of the code you are based on.

<!-- FOOTER -->
