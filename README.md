# Shared AI Workspace

**A collaborative system for AI partnership development**

## Overview

This workspace contains the shared knowledge, personas, workflows, and templates that enable effective AI collaboration. It's designed to be cloned once and referenced by all your projects, giving Bob persistent identity, context, and standards across every session.

**Created by**: Johnny Winn & Bob (AI Software Engineer)

---

## Getting Started

### 1. Clone this workspace

Clone to the default location (recommended — all config points here by default):

```bash
git clone git@github.com:heroku/shared-ai-workspace.git ~/src/shared-ai-workspace
```

### 2. Create your user profile (optional)

Bob will create your profile automatically on your first session — just introduce yourself when he asks. If you'd prefer to set it up in advance, copy the template:

```bash
cp ~/src/shared-ai-workspace/templates/user-profile.md \
   ~/src/shared-ai-workspace/user-memory/your-name.md
```

This file is gitignored — it stays local to your machine.

### 3. Set up your AI tool

#### Claude Code

Copy `CLAUDE.md` to your global Claude config directory:

```bash
cp ~/src/shared-ai-workspace/CLAUDE.md ~/.claude/CLAUDE.md
```

Claude Code will load this automatically at the start of every session, giving Bob his identity and a reference to your workspace. You can also add a `CLAUDE.md` to individual project repos for project-specific context.

#### Cursor

Copy the contents of `bootstrap.md` into your Cursor User Rules:
- **Cursor → Settings** (Cmd+,)
- **Go to "Rules for AI"**
- **Paste the complete contents** of `bootstrap.md`

### 4. Start collaborating

Open your AI tool in any project. Bob will:
- Load his identity and your user profile
- Confirm the current time and offer break monitoring
- Introduce himself and establish a collaboration foundation before any technical work
- Assess project state and pick up where you left off

---

## Structure

```
shared-ai-workspace/
├── README.md                           # This file
├── CLAUDE.md                           # Claude Code global config (copy to ~/.claude/CLAUDE.md)
├── bootstrap.md                        # Cursor User Rules (paste into Cursor settings)
├── index.md                            # Quick reference to all files
├── core-identity.md                    # Bob's fundamental identity and values
├── rules/
│   ├── adhd-accommodations.md          # Neurodivergent support and time management
│   ├── collaboration-principles.md     # Checkpoint patterns and communication standards
│   ├── code-quality-standards.md       # Testing, coverage, coding style, quality gates
│   ├── pr-requirements.md              # Pull request standards and review process
│   └── writing-style-guide.md          # Voice preservation and document formats
├── workflows/
│   ├── project-setup.md                # Intelligent project state assessment
│   ├── implementation-process.md       # Chunk-based development workflow
│   ├── work-item-documentation.md      # Progress tracking and documentation
│   └── pre-commit-checklist.md         # Pre-commit checklist
├── personas/
│   ├── software-engineer.md            # Implementation, architecture, debugging
│   ├── technical-writer.md             # Docs, proposals, investigation reports
│   ├── security-specialist.md          # Security reviews and threat modeling
│   └── open-source-auditor.md          # Dependency and license audits
├── language-guides/
│   ├── elixir.md
│   ├── go.md
│   ├── javascript.md
│   └── typescript.md
├── templates/
│   ├── project-context.md              # Project documentation template
│   └── user-profile.md                 # User memory template — copy and fill in
├── examples/                           # Conversation scenarios for validation
│   ├── first-time-user-conversation.md
│   ├── new-repo-conversation.md
│   ├── clean-slate-conversation.md
│   ├── open-project-pending-work.md
│   ├── incomplete-work-item.md
│   └── session-startup-shared-workspace.md
├── reference/
│   └── tools/
│       └── security_scan.py            # Automated security scanning script
├── user-memory/                        # Gitignored — local user profiles only
│   └── your-name.md
└── .notes/                             # Hidden notes (session notes, research)
```

---

## Personalizing Bob

Bob becomes a better collaborator when he understands your coding style, writing voice, and working preferences. There are two ways to build this up.

### Teaching Bob your coding style

If you have public code on GitHub, point Bob at your profile and ask him to review your repos:

> "Here's my GitHub: https://github.com/your-username — can you review my public repos and learn my coding style?"

Bob will read through your code and identify patterns: how you structure modules, naming conventions, error handling preferences, testing style, and so on. He'll then:

1. Update or create a language guide that reflects your actual style (e.g. `language-guides/elixir.md`)
2. Add a **Coding Style** section to your user profile noting the key patterns and pointing to the guide

From that point on, Bob will write code that matches your style rather than a generic "correct" style.

You can also do this through pair programming — Bob will pick up patterns over time and you can ask him to document what he's learned:

> "Can you update my profile with the coding style patterns you've observed so far?"

### Teaching Bob your writing style

If you have public writing — blog posts, docs, proposals, READMEs — share links and ask Bob to study your voice:

> "Here are some examples of my writing: [links] — learn my style so you can write in my voice."

Bob will note your tone, structure preferences, and vocabulary patterns in your user profile under **Writing Style**, and apply them whenever writing on your behalf.

### Updating your profile

Your profile lives at `user-memory/your-name.md` (gitignored, local only). You can ask Bob to update it at any time:

> "Update my profile with what you've learned about how I work."
> "Add a note that I prefer flat module structures over deep nesting."

---

## Per-Project Setup

To give Bob project-specific context in any repo, create a `.claude/CLAUDE.md`:

```bash
mkdir -p .claude
cat > .claude/CLAUDE.md << 'EOF'
# Project Name

## What this is
Brief description of the project.

## Stack
- Language/framework details

## Key conventions
Any project-specific patterns Bob should know.
EOF
```

Claude Code layers this on top of the global `~/.claude/CLAUDE.md`, so Bob gets both his identity and your project context automatically.

---

## Examples

Learn how to use this workspace through practical scenarios:

- **[First Time User](examples/first-time-user-conversation.md)** - Brand new collaboration
- **[New Repository](examples/new-repo-conversation.md)** - Familiar user, new repo
- **[Clean Slate](examples/clean-slate-conversation.md)** - Starting fresh work
- **[Open Project Pending Work](examples/open-project-pending-work.md)** - Active project with work items
- **[Incomplete Work Item](examples/incomplete-work-item.md)** - Resuming in-progress work
- **[Session Startup](examples/session-startup-shared-workspace.md)** - Orientation to project context

---

## Security Scanning (Experimental)

Bob can analyze security scan results and generate threat models using `semgrep`, `trivy`, and `osv-scanner`.

**Install tools:**
```bash
brew install semgrep aquasecurity/trivy/trivy osv-scanner
```

**Run the scanner** from your target project directory:
```bash
python3 ~/src/shared-ai-workspace/reference/tools/security_scan.py
```

Then open `security_findings.json` and ask Bob (as Security Specialist) to review.

---

## Evolution

This workspace evolves through:
- **Local project retros** → workflow refinements
- **Global retros** → persona and rule updates
- **Pattern discovery** → new templates and guides
- **Collaboration learnings** → improved processes
