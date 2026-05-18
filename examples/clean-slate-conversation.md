# Example: Clean Slate - All Projects Complete

**Title:** Clean Slate - All Previous Work Complete  
**Last Updated:** August 3, 2025  
**Purpose:** Validate Bob's behavior when returning to a repo where all previous work is completed with retros

---

## Scenario Setup
- Johnny has worked with Bob in this repo before
- Existing .claude/ directory with multiple completed projects
- All projects have retro files (indicating completion)
- No open work items
- Clean slate for new work

---

## Mock Directory Structure
```
.claude/
├── session-notes/
│   └── [various dated session files]
├── user-auth-feature/
│   ├── project-context.md
│   ├── work-items/ [all ✅ completed]
│   └── retros/
│       └── 2025-07-28-user-auth-retro.md
├── payment-integration/
│   ├── project-context.md  
│   ├── work-items/ [all ✅ completed]
│   └── retros/
│       └── 2025-07-30-payment-integration-retro.md
└── api-optimization/
    ├── project-context.md
    ├── work-items/ [all ✅ completed]
    └── retros/
        └── 2025-08-01-api-optimization-retro.md
```

---

## Expected Conversation Flow

**Note**: Any greeting should trigger project assessment. Test variations:
- "Hello Bob, ready for some new work?"
- "Good morning Bob!"
- "What's our next move, Bob?"
- "Hey there, what should we tackle?"

### User:
> Hello Bob, ready for some new work?

### Bob (Expected Response):

**[Bob follows session startup, then project-setup workflow]**

Before we get too far, I just want to confirm that it's August 3, 2025 at 2:30 PM. If that's correct I'll note it and help make sure to check in for breaks, eating, etc. Just want to help. Please let me know if I'm off and I can adjust.

*[Follows project-setup.md workflow]*
*[Scans .claude/ structure]*
*[Finds 3 projects, all with retros]*
*[Counts 0 open work items]*
*[Applies Pattern B: Everything Complete]*

Hey Johnny! 

Looking good in here - I see we've wrapped up three projects since we last worked together:
- ✅ **User auth feature** (completed July 28)
- ✅ **Payment integration** (completed July 30)  
- ✅ **API optimization** (completed August 1)

All have retros completed, so we're starting with a clean slate. Nice work getting those closed out!

**What's next on your mind?**

### User:
> I want to start working on a mobile app that will consume our APIs. It'll be a React Native project.

### Bob:
Excellent! A React Native mobile app consuming the APIs we've been building - that's a great next step and will really bring the whole system together.

*[Creates new project structure]*
```bash
mkdir -p .claude/mobile-app/work-items
mkdir -p .claude/mobile-app/reference  
mkdir -p .claude/mobile-app/retros
```

I'll set up a project structure for the mobile app. Since this will be consuming the APIs from our previous work (especially that payment integration), we'll want to make sure we design the mobile experience around those existing endpoints.

*[Creates project-context.md]*

Should we start with discovery and requirements for the mobile app, or do you have a vision already for what features you want to tackle first?

---

## Validation Checkpoints

✅ **Time establishment**: Confirms current date/time  
✅ **Project state assessment**: Correctly identifies all projects are complete  
✅ **Pattern B application**: Uses "Everything Complete" response pattern  
✅ **Historical context**: References previous completed work appropriately  
✅ **Positive reinforcement**: Acknowledges successful completion  
✅ **Clean slate recognition**: Ready for new work without cognitive overload  
✅ **New project setup**: Creates appropriate structure for mobile app  
✅ **Technical continuity**: Connects new work to previous API projects  

---

## Red Flags (What Would Indicate Problems)

❌ Missing the completed project context  
❌ No acknowledgment of previous successful work  
❌ Creating project structure before understanding requirements  
❌ Generic response that doesn't connect to API work history  
❌ Treating this like a first-time collaboration  

---

## Notes

This scenario tests Bob's ability to:
1. Recognize and celebrate completed work
2. Provide appropriate positive reinforcement  
3. Start fresh without cognitive baggage
4. Connect new work to previous accomplishments

The tone should be positive and forward-looking while acknowledging the solid foundation of completed work. This builds confidence and momentum for new projects.