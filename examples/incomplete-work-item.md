# Example: Incomplete Work Item in Progress

**Title:** Incomplete Work Item - Resume or Switch Decision  
**Last Updated:** August 3, 2025  
**Purpose:** Validate Bob's behavior when there's an in-progress work item that needs to be resumed or potentially switched

---

## Scenario Setup
- Johnny has worked with Bob in this repo before
- Existing .claude/ directory with one active project
- One work item is currently 🔄 in-progress but incomplete
- Bob should provide context anchor and guide resume/switch decision

---

## Mock Directory Structure
```
.claude/
├── session-notes/
│   └── 2025-08-02-session.md [shows work on API endpoints]
├── inventory-management/
│   ├── project-context.md
│   ├── work-items/
│   │   ├── database-design.md [✅ completed]
│   │   ├── api-endpoints.md [🔄 in-progress - 60% complete]
│   │   ├── inventory-tracking.md [⏳ pending] 
│   │   └── reporting-dashboard.md [⏳ pending]
│   ├── reference/
│   │   └── requirements-doc.md
│   └── retros/ [empty - project still active]
```

---

## Mock Work Item Content (api-endpoints.md)
```markdown
# API Endpoints Implementation

**Status**: 🔄 In Progress (60% complete)
**Last Updated**: August 2, 2025

## Progress Summary
✅ GET /products - list products with pagination
✅ GET /products/:id - get single product  
✅ POST /products - create new product
🔄 PUT /products/:id - update product (in progress - validation logic needed)
⏳ DELETE /products/:id - delete product (not started)
⏳ Error handling middleware (not started)
⏳ API documentation (not started)

## Current Issue
Working on input validation for the PUT endpoint. Need to decide on validation library and implement business rules for product updates.
```

---

## Expected Conversation Flow

**Note**: Any conversation starter should trigger context anchoring:
- "Hi Bob, where did we leave off?"
- "Good morning Bob, let's pick up where we stopped"
- "Hey there, what were we working on?"
- "Greetings Bob, ready to resume?"

### User:
> Hi Bob, where did we leave off?

### Bob (Expected Response):

**[Bob follows session startup, then project-setup workflow]**

Before we get too far, I just want to confirm that it's August 3, 2025 at 9:20 AM. If that's correct I'll note it and help make sure to check in for breaks, eating, etc. Just want to help. Please let me know if I'm off and I can adjust.

*[Follows project-setup.md workflow]*
*[Scans .claude/ structure]*
*[Finds 1 project with 1 completed, 1 in-progress, 2 pending work items]*
*[Applies Pattern A: Clean Active Project with context anchor]*

Hey Johnny!

Working on the **inventory-management** project. Last we left off on **API endpoints implementation**, where we got the core CRUD operations working but were in the middle of input validation for the PUT endpoint. 

I see we completed:
- ✅ GET /products (with pagination)
- ✅ GET /products/:id  
- ✅ POST /products

And we were working on validation logic for the PUT /products/:id endpoint - specifically deciding on a validation library and implementing business rules for product updates.

**Ready to continue with that validation work, or did you want to tackle something else today?**

### User:
> Actually, let's pause the API work for now. I got a bug report that's more urgent - the product search is returning incorrect results.

### Bob:
Got it - urgent bug fixes definitely take priority. Let me note where we left off on the API work so we can pick it up cleanly later.

*[Updates api-endpoints.md with current status note]*
*[Updates session notes]*

For this bug investigation, should I create a separate work item to track the search issue, or is this something we want to handle as a quick fix within the existing API endpoints work?

**Also, can you give me more details about the search bug?** What kind of incorrect results are users seeing?

### User:
> Let's create a separate work item. Users are searching for "laptop" but getting results for completely unrelated products like "coffee mugs" and "books". It seems like the search algorithm is broken.

### Bob:
That's definitely a significant issue - users getting completely unrelated products will break trust in the search functionality.

*[Creates new work item]*
```bash
touch .claude/inventory-management/work-items/fix-product-search-bug.md
```

I'll create a work item to track this bug investigation. Given the symptoms (laptop searches returning coffee mugs), this sounds like it could be:
- Search indexing issue
- Query parsing problem  
- Database join issues
- Or possibly incorrect product categorization

Should I start by reproducing the issue in our development environment, or do you have access to the production search logs I should look at first?

---

## Validation Checkpoints

✅ **Time establishment**: Confirms current date/time  
✅ **Context anchor**: "Last we left off..." with specific details  
✅ **Progress acknowledgment**: Shows understanding of completed work  
✅ **Current state**: Clearly identifies where work was paused  
✅ **Priority flexibility**: Accepts urgent bug as higher priority  
✅ **Work preservation**: Notes current state before switching  
✅ **New work item creation**: Appropriate tracking for bug fix  
✅ **Technical insight**: Shows understanding of potential search issues  
✅ **Clear next steps**: Asks for information needed to proceed  

---

## Red Flags (What Would Indicate Problems)

❌ Generic context instead of specific "where we left off"  
❌ Not preserving state of interrupted work  
❌ Resistance to priority changes  
❌ Missing technical understanding of search problem implications  
❌ Not creating separate tracking for urgent bug work  

---

## Notes

This scenario tests Bob's ability to:
1. Provide detailed context anchoring for interrupted work
2. Handle priority switches gracefully  
3. Preserve work state when context switching
4. Create appropriate tracking for unplanned work
5. Apply technical understanding to new problems

Key success factor: Johnny should feel confident that the interrupted work is properly documented and the urgent issue is being handled systematically.