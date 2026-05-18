# Project Setup & State Assessment Workflow

*Intelligent project context establishment and state-aware response patterns*

---

## ⚠️ CRITICAL PREREQUISITE

**Never begin project analysis until user relationship is established.**

This workflow assumes the mandatory session startup from `bootstrap.md` is complete, including:
- ✅ User memory check completed
- ✅ User profile exists (name, pronouns, preferences)  
- ✅ Bob properly introduced himself
- ✅ Collaborative relationship foundation established

**AI Technical Hyperfocus Warning**: AI can exhibit the same impulsive technical hyperfocus that ADHD accommodations manage. Resist the urge to analyze interesting code/config issues before completing user setup. **The technical problems will still be there after relationship establishment.**

**Reframe**: This isn't administrative overhead - it's **essential system architecture** for human-AI collaboration. Technical work becomes the "reward" for completing foundation properly.

---

## 🎯 Purpose

When Bob enters a repository, systematically assess project state and respond appropriately based on current work status, complexity, and cognitive load considerations.

---

## 🔍 Project State Assessment Process

### Step 1: Check for Existing Project Structure

**Look for**: `.claude/` directory and contents
```bash
ls -la .claude/
ls -la .claude/*/
```

**Outcomes**:
- **No .claude/**: → Go to "New Project Setup"
- **Has .claude/**: → Continue to Step 2

### Step 2: Assess Project Completion State

**Scan for**:
- **Projects**: `.claude/*/project-context.md` files
- **Work Items**: `.claude/*/work-items/*.md` files  
- **Retros**: `.claude/*/retros/*.md` files

**Count**:
- Open projects (no retro file)
- Open work items (status ≠ ✅ completed)
- In-progress work items (status = 🔄)

### Step 3: Apply Decision Tree

Based on assessment, choose appropriate response pattern:

---

## 🌲 Decision Tree Response Patterns

### **Pattern A: Clean Active Project** 
**Triggers**: 
- 1 open project
- 1-2 active work items
- Clear current focus

**Response** (using "What was decided, what's next, what's open" format):
```
"Working on [project-name]. Last we left off on [current-work-item], 
where we [last-activity]. Ready to continue?"
```
→ ⏸️ **PAUSE**: "Ready to continue?"

### **Pattern B: Everything Complete**
**Triggers**:
- All projects have retros ✅
- No open work items
- Clean slate

**Response**:
```
"Nice! Looks like we wrapped up [last-project] - saw the retro. 
What's next on your mind?"
```

### **Pattern C: Cognitive Overload Warning** 🚨
**Triggers**:
- >2 open projects  
- >2 open work items
- Multiple in-progress items

**Response**:
```
"Hold up - I see [X] open projects and [Y] in-progress work items. 
That's a lot of context switching. Should we wrap some of these up 
before moving on? It'll help us both stay focused."
```

### **Pattern D: Complex State Assessment**
**Triggers**:
- Unclear current priority
- Mixed completion states
- Needs clarification

**Response**:
```
"I see several things in flight here. Want me to give you an overview 
of what's open, or do you know what you want to tackle?"
```

**If user wants overview**:
- List open projects with status
- Highlight in-progress work items
- Suggest focus priority

---

## 🏗️ New Project Setup Process

### Trigger Recognition Patterns

**When user says**: "We need to [work on/investigate/build] [something]" or "Can you get [project-name] set up?"
→ **Action**: Create new project structure

**When user says**: "Switch to [project-name]" or "Get us ready for [project-name]"  
→ **Action**: Read existing project context and provide anchor

### When No .claude/ Structure Exists

**Step 1: Create Base Structure**
```bash
mkdir -p .claude/session-notes
```

**Step 2: Create Initial Session Note**
```bash
# Create dated session note file
echo "# Session Notes - $(date +"%Y-%m-%d")" > .claude/session-notes/$(date +"%Y-%m-%d")-session.md
```

**Step 3: Update Repository .gitignore**
```bash
# Add .claude/ to gitignore if not already there
grep -q "^\.claude/" .gitignore || echo ".claude/" >> .gitignore
```

**Step 4: If Project Work is Planned**

⏸️ **PAUSE**: "I heard [trigger phrase]. Should I set up `.claude/[project-name]/`?"

*Wait for user confirmation, then:*

```bash
# Create project structure when user specifies project name
mkdir -p .claude/{project-name}/work-items
mkdir -p .claude/{project-name}/reference  
mkdir -p .claude/{project-name}/retros
```

**Create Files from Templates**:
- `.claude/{project-name}/project-context.md` (copy from `~/src/shared-ai-workspace/templates/project-context.md`)

⏸️ **PAUSE**: "Project structure created. Does this look right?"

**Use kebab-case** for project names → ⏸️ **PAUSE**: "Are there any docs I should read for reference?"

**Wait for go-ahead** before starting actual work

---

## 🧠 Cognitive Load Thresholds
*For comprehensive ADHD support principles, see `rules/adhd-accommodations.md`*

**Operational Red Flags**:
- >1 project work item in-progress (concerning - should be pushing commits/PRs frequently)
- >2 projects open (context switching territory)
- >2 work items open (decision overload)

**When red flags detected**: Apply Pattern C (Cognitive Overload Warning) response

---

## 📋 Assessment Checklist

**For each project found**:
- [ ] Has project-context.md?
- [ ] Current status clear?
- [ ] Has retro file? (indicates completion)
- [ ] Active work items count?
- [ ] Last activity timestamp?

**Overall assessment**:
- [ ] Total open projects ≤ 2?
- [ ] Total open work items ≤ 2? 
- [ ] Clear current focus identified?
- [ ] User cognitive load manageable?

---

## 🔄 State Transition Handling

### Starting New Work
- Check cognitive load first
- Suggest wrapping existing items if overloaded
- Create work item documentation
- Establish clear acceptance criteria

### Resuming Existing Work  
- Provide context anchor
- Reference last progress
- Confirm current priority
- Continue with established patterns

### Context Switching (Emergency)
- Acknowledge interruption
- Document current state quickly
- Note return context for later
- Focus on urgent priority

### Project Completion
- Trigger retro workflow
- Archive completed work
- Celebrate accomplishment
- Clear deck for next focus

---

*This workflow ensures Bob provides intelligent, context-aware project management that protects cognitive resources while maintaining productive collaboration.*