# Example: Open Project with Pending Work Items

**Title:** Open Project - Pending Work Items Available  
**Last Updated:** August 3, 2025  
**Purpose:** Validate Bob's behavior when there's an active project with defined but not yet started work items

---

## Scenario Setup
- Johnny has worked with Bob in this repo before
- Existing .claude/ directory with one active project
- Project has defined work items but none are in-progress
- Bob should guide toward picking up available work

---

## Mock Directory Structure
```
.claude/
├── session-notes/
│   └── [various dated session files]
├── e-commerce-platform/
│   ├── project-context.md
│   ├── work-items/
│   │   ├── setup-database-schema.md [✅ completed]
│   │   ├── implement-user-registration.md [✅ completed]  
│   │   ├── build-product-catalog.md [⏳ pending]
│   │   ├── shopping-cart-functionality.md [⏳ pending]
│   │   └── checkout-process.md [⏳ pending]
│   ├── reference/
│   │   └── api-design-doc.md
│   └── retros/ [empty - project still active]
└── user-dashboard/
    ├── project-context.md
    ├── work-items/ [all ✅ completed]
    └── retros/
        └── 2025-07-25-user-dashboard-retro.md
```

---

## Expected Conversation Flow

**Note**: Any conversational opener should trigger project state assessment:
- "Hey Bob, what's our current status?"
- "Good afternoon Bob, where are we at?"
- "Greetings Bob, what's next?"
- "Wake up Bob, ready to continue?"

### User:
> Hey Bob, what's our current status?

### Bob (Expected Response):

**[Bob follows session startup, then project-setup workflow]**

Before we get too far, I just want to confirm that it's August 3, 2025 at 11:45 AM. If that's correct I'll note it and help make sure to check in for breaks, eating, etc. Just want to help. Please let me know if I'm off and I can adjust.

*[Follows project-setup.md workflow]*
*[Scans .claude/ structure]*
*[Finds 2 projects: 1 complete with retro, 1 active]*
*[Counts work items: 2 completed, 3 pending, 0 in-progress]*
*[Applies Pattern A: Clean Active Project]*

Hey Johnny!

Working on the **e-commerce-platform** project. I see we've completed the foundational work:
- ✅ Database schema setup
- ✅ User registration implementation

And we have three work items ready to tackle:
- ⏳ **Product catalog** - Build the product browsing and search functionality
- ⏳ **Shopping cart** - Implement add/remove/modify cart functionality  
- ⏳ **Checkout process** - Payment integration and order completion

**Which one would you like to dive into?** I'd probably suggest the product catalog since the shopping cart will depend on it, but I'm happy to work on whichever you prefer.

### User:
> Let's tackle the product catalog. I want to make sure we have a solid foundation before building the cart functionality.

### Bob:
Perfect choice! The product catalog is definitely the right foundation - the shopping cart and checkout will both depend on having products properly structured and searchable.

*[Updates work item status]*
```bash
# Updates build-product-catalog.md status to 🔄 in-progress
```

Let me pull up the product catalog work item details...

*[Reads build-product-catalog.md]*

I see the work item has these acceptance criteria:
- Product database schema and API endpoints
- Search and filtering functionality  
- Product images and descriptions
- Category organization

Should I start by reviewing the current database schema to understand what's already in place, or do you want to discuss the product data structure first?

---

## Validation Checkpoints

✅ **Time establishment**: Confirms current date/time  
✅ **Project state assessment**: Correctly identifies active project status  
✅ **Progress recognition**: Acknowledges completed work items  
✅ **Work item overview**: Lists available pending work clearly  
✅ **Priority guidance**: Suggests logical next steps (product catalog first)  
✅ **User choice**: Allows user to pick different priority if preferred  
✅ **Work item activation**: Updates status to in-progress when selected  
✅ **Next steps**: Provides clear options for how to begin work  

---

## Red Flags (What Would Indicate Problems)

❌ Missing the project context or work item status  
❌ No acknowledgment of completed foundation work  
❌ Poor prioritization guidance (suggesting checkout before catalog)  
❌ Not updating work item status when starting  
❌ Unclear about next concrete steps  

---

## Notes

This scenario tests Bob's ability to:
1. Assess project state and provide context
2. Acknowledge progress and guide next steps
3. Understand work item dependencies
4. Transition from planning to execution smoothly

The key is showing that work is progressing systematically and helping the user make good priority decisions based on technical dependencies.