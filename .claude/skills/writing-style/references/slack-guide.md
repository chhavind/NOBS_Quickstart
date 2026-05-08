# Slack Communication Guide

This guide covers how to apply the writing style to Slack messages while adapting to the more informal, real-time nature of chat communication.

## Table of Contents
1. [Slack-Specific Principles](#slack-specific-principles)
2. [Message Types](#message-types)
3. [Formatting in Slack](#formatting-in-slack)
4. [Thread vs. Channel](#thread-vs-channel)
5. [Common Scenarios](#common-scenarios)
6. [Common Pitfalls](#common-pitfalls)

---

## Slack-Specific Principles

### 1. Respect Attention (Especially @channel)

**@channel and @here are expensive:**
- Interrupts everyone immediately
- Only use for urgent, relevant-to-all information
- If in doubt, don't use it

**When to use @channel:**
✅ Production outage
✅ Office closed tomorrow
✅ All-hands meeting in 10 minutes

**When NOT to use @channel:**
❌ Project updates (use regular message)
❌ Questions for specific people (mention them directly)
❌ Nice-to-know information (use #announcements)

---

### 2. Brevity Matters More

- Slack is real-time; people scan quickly
- Target: 1-3 sentences for most messages
- Use threads for longer discussions

---

### 3. Use Visual Formatting

Slack has formatting tools—use them:
- **Bold** for key terms
- • Bullets for lists
- ✅ ⚠️ ❌ Emoji for quick status
- Code blocks for technical content
- Line breaks for readability

---

### 4. Different Formality Than Email

**More casual is fine:**
- Shorter sentences
- Fragments okay
- No sign-off needed
- More emoji (but not excessive)

**Still professional:**
- No AI slop words
- No padding phrases
- Clear and direct
- Active voice

---

## Message Types

### 1. Status Update

**Structure:**
```
[Topic/project name]

[Quick status with emoji]
[Key progress or blocker]

[Next step or timeline]
```

**Examples:**

**Simple update:**
```
Customer Portal update:
✅ OAuth working
✅ Data sync complete
⚠️ Webhook rate limits (working with vendor)

Still on track for Friday deploy.
```

**Update with blocker:**
```
Mobile app status:
⚠️ Delayed 1 week (April 5 → April 12)

Cause: Security review found 3 critical issues
Fix: All 3 engineers on it, daily reviews

Will confirm April 12 by Monday.
```

**Progress update:**
```
API redesign progress:

Week 1: ✅ Complete
• New auth endpoints live
• Rate limiting implemented
• Response time improved 40%

Week 2: Starting today
• Pagination
• Webhooks
• Documentation
```

---

### 2. Question

**Structure:**
```
[Brief context]

[Specific question]

[Relevant details if needed]
```

**Examples:**

**Technical question:**
```
Deployment question:

Getting this error when deploying to staging:
```
Error: Database connection timeout after 30s
```

Started after yesterday's pipeline update. Anyone else seeing this?
```

**Decision question:**
```
Mobile app colors:

Should we use brand blue (#0066CC) or a lighter shade (#3399FF) for primary buttons?

Context: Brand blue passes WCAG AA but is darker than typical mobile apps. Lighter shade is more common but doesn't pass contrast requirements.

Need to decide by tomorrow. Thoughts?
```

**Quick question:**
```
Quick Q: What's the API endpoint for user profile updates?

(Checked docs but getting 404 on /api/users/profile)
```

---

### 3. Announcement

**Structure:**
```
[What's changing and when - lead with this]

[Key details in bullets or short lines]

[Where to go for questions]
```

**Examples:**

**Team change:**
```
Team calendar change starts Monday:

No meetings on Fridays (focus time for deep work)

Exceptions:
• Customer calls
• Urgent incidents

Questions → #ask-leadership
```

**Tool change:**
```
Switching to Figma starting April 1:

What to do:
• Move designs from Sketch by March 31
• Training session Wednesday 2pm (calendar invite sent)
• #figma-help channel for questions

Why: Better collaboration, integrates with dev tools, free for whole team
```

**Process change:**
```
New PR review process starts Monday:

Changes:
• All PRs need 2 approvals (was 1)
• Security team auto-tagged on auth changes
• Auto-deploy to staging after approval

Why: Caught 3 bugs last month that 2nd reviewer would have spotted

Questions? Thread below or DM me
```

---

### 4. Praise/Recognition

**Structure:**
```
[Direct recognition with emoji]

[Specific accomplishment(s)]

[Impact or why it matters]
```

**Examples:**

**Individual recognition:**
```
Huge props to @sarah! 🎉

Customer portal shipped 3 days early because she:
• Redesigned checkout when testing showed issues
• Jumped in to help backend team with API bug
• Wrote docs so support was ready at launch

This is what ownership looks like. Thank you!
```

**Team recognition:**
```
Big win for the mobile team! 🚀

Shipped iOS app yesterday:
• 4.8 stars (250 reviews in first day)
• <1% crash rate
• 10K downloads already

@tom @lisa @james - excellent work
```

**Quick thanks:**
```
Thanks @alex for the quick review on that PR. Unblocked me same-day 👍
```

---

### 5. Alert/Problem

**Structure:**
```
[What's wrong with severity emoji]

[Impact]

[What's being done]

[Timeline or next update]
```

**Examples:**

**Critical issue:**
```
🚨 Production outage: Login broken

Impact: Users can't log in (500 error). ~200 attempts failing.

Status: Engineering investigating. Issue started 10 min ago.

Updates in this thread every 15 min.
```

**Resolved issue:**
```
✅ Resolved: Login working again

Outage: 45 minutes (3:15pm - 4:00pm)
Affected: ~200 users

Cause: Database connection pool exhausted
Fix: Increased pool size, added monitoring

Post-mortem: Will share Friday
```

**Warning:**
```
⚠️ Heads up: API maintenance tonight 11pm-12am PT

Impact: 1 hour downtime for mobile app
Web app unaffected

We'll post in #incidents when starting/complete.
```

---

## Formatting in Slack

### Use Bold for Emphasis

```
✅ Good:
**Design complete**: All 12 screens approved
**Backend**: 3 API endpoints remaining

❌ Too plain:
Design complete: All 12 screens approved
Backend: 3 API endpoints remaining
```

---

### Use Emoji for Quick Status

**Status indicators:**
- ✅ Done/working
- ⚠️ Warning/issue
- ❌ Blocked/failed
- 🚀 Launched/shipped
- 🚧 In progress
- ⏸️ Paused

**Example:**
```
Sprint progress:

✅ User profile page
🚧 Payment integration (80% done)
⚠️ Email notifications (blocked on vendor)
```

---

### Use Bullets for Lists

```
✅ Good:
This week:
• Ship mobile app
• Fix API bug
• Update documentation

❌ Harder to read:
This week: Ship mobile app, fix API bug, update documentation
```

---

### Use Line Breaks

```
✅ Good (scannable):
Customer Portal update:

Status: On track for Friday

Progress this week:
• Design complete
• Backend 90% done
• Testing scheduled for Thursday

❌ Hard to scan:
Customer Portal update: Status is on track for Friday. Progress this week includes design complete, backend 90% done, and testing scheduled for Thursday.
```

---

### Use Code Formatting

**For errors:**
```
Getting this error:
```
Error: Connection timeout after 30s
```
```

**For commands:**
```
Run this to fix:
`npm install && npm run build`
```

**For file paths:**
```
Check `src/api/auth.ts` line 47
```

---

### Use Quotes for Emphasis

```
Engineering team feedback on new feature:

"This is exactly what we needed. Saves us 2 hours a day."
- @sarah

"Much easier than the old workflow."
- @tom
```

---

## Thread vs. Channel

### When to Use Threads

✅ **Use threads for:**
- Replies to a message
- Detailed discussions
- Troubleshooting help
- Questions with follow-up
- Anything that could create notification noise

**Example:**
```
Channel message:
Mobile app status: Delayed 1 week (April 5 → April 12)

Thread replies:
- "What caused the delay?"
- "Do we need to update customers?"
- "Should marketing change the launch plan?"
```

---

### When to Use Channel

✅ **Use channel for:**
- Important updates everyone should see
- New topics
- Announcements
- Status updates that need visibility

**Example:**
```
Channel message:
🚨 Production outage: Login broken

Updates will be in this thread →
```

---

### Thread Best Practices

**1. Summarize threads back to channel**

When a thread resolves something important:
```
Thread summary:

Decided to ship web April 5, mobile April 12 (separate launches).

@alex approved. Engineering adjusting sprint plan.
```

**2. Use "Also send to #channel" for important replies**

When your threaded reply is important for everyone to see, check "Also send to channel"

**3. Don't bury decisions in threads**

If a decision was made in a thread, post it to the channel:
```
Decision (from thread above):

We're buying Amplitude instead of building custom analytics.

Implementation starts April 1. @sarah leading.
```

---

## Common Scenarios

### Scenario 1: Asking for Help

❌ **Bad:**
```
Hey everyone, I hope you're all having a good day! I'm working on something and I've run into a bit of an issue that I was hoping someone might be able to help me with if they have time. Has anyone worked with the deployment pipeline recently? I'm getting some errors but I'm not entirely sure what's causing them. It might be related to the recent changes but I'm not certain. Any thoughts or suggestions would be greatly appreciated! Thanks so much in advance for any help you can provide!
```

✅ **Good:**
```
Deployment pipeline question:

Getting this error:
```
Error: Database connection timeout
```

Started after yesterday's update. Anyone else seeing this?

(Checked #engineering-docs, didn't find anything)
```

---

### Scenario 2: Sharing Status

❌ **Bad:**
```
Just wanted to give everyone a quick update on the Customer Portal project. I think things are generally going pretty well overall. We've been making good progress on most fronts, though there are a few small challenges we're working through. I believe we're still roughly on track for the timeline we discussed, though we'll need to keep monitoring a couple of things closely. I'll try to share more details soon. Let me know if anyone has questions!
```

✅ **Good:**
```
Customer Portal update:
✅ On track for April 5 launch

This week:
• Design complete (all 12 screens)
• Backend 90% done (3 endpoints left)
• User testing Thursday

Next week: QA + bug fixes
```

---

### Scenario 3: Escalating an Issue

❌ **Bad:**
```
@channel Hey everyone, sorry to bother you but there's something that's come up that I think we should probably look at. It seems like there might be some kind of issue with the login system and it's possible some users could be affected. I'm not entirely sure how serious it is but I thought I should mention it. Can someone take a look when they get a chance?
```

✅ **Good:**
```
🚨 @channel Production issue: Login failing

Impact: Users getting 500 error (~50 failed logins last 5 min)

@alex investigating now. Updates in thread.
```

(Save @channel for real emergencies)

---

### Scenario 4: Making an Announcement

❌ **Bad:**
```
@channel Hello everyone! I hope you're all doing well. I wanted to take a moment to share some exciting news with the team. We've been working on something behind the scenes and we're really pleased to announce that we'll be making some changes to how we handle meetings. This has been something we've been thinking about for a while and we believe it will help improve how the team works together. More details will be coming in the near future, but we wanted to give everyone a heads up. Stay tuned!
```

✅ **Good:**
```
Team update: No meetings on Fridays starting April 1

Why: 73% requested more focus time in survey

Exceptions: Customer calls, urgent issues

Move existing Friday meetings by March 25. Questions → #ask-leadership
```

(Don't use @channel unless urgent and relevant to everyone)

---

### Scenario 5: Giving Recognition

❌ **Bad:**
```
I just wanted to take a moment to recognize the really great work that @sarah has been doing on the customer portal project. She's been putting in a lot of effort and I think her contributions have been really valuable. The team really appreciates her positive attitude and willingness to help out. Great job Sarah!
```

✅ **Good:**
```
Huge props to @sarah! 🎉

Customer Portal shipped 3 days early because she:
• Redesigned checkout when testing showed problems
• Helped backend team debug API issues
• Wrote docs so support was ready

This is what ownership looks like. Thank you!
```

---

### Scenario 6: Requesting Feedback

❌ **Bad:**
```
Hey team, I was wondering if maybe some of you might have time to potentially take a look at this proposal I've been working on? It would be great to get some feedback if anyone has a chance. No pressure though! Let me know if you have any thoughts or suggestions. Thanks!
```

✅ **Good:**
```
Feedback request: API redesign proposal

Doc: [link]
Need: Your input on architecture approach (Option A vs B)
By: Friday EOD

Takes ~15 min to read. Comment in doc or reply here.

@alex @sarah - especially want your input (you'll be implementing)
```

---

## Common Pitfalls

### Pitfall 1: Too Much Text

❌ **Bad:**
```
Hey team, I wanted to provide you all with a comprehensive update on where we are with the Customer Portal project since I know many of you have been asking about progress and I think it's important that everyone stays informed about what's happening. Overall I think things are going pretty well and we've been making solid progress across most areas of the project, though there have been some challenges that have come up that we've had to work through. The design phase has been completed and all of the screens have been approved by the stakeholders, which is great news. On the backend development front, we're making good progress there as well, though we still have a few API endpoints that need to be finished before we can move forward with the integration work. We've also conducted some user testing which went reasonably well, with most users able to complete the main tasks, though there were a few areas where we saw some confusion that we'll need to address. Looking ahead to next week, we're planning to start the QA phase, assuming that the remaining backend work gets completed by the end of this week, which we think is likely though there is a small risk it could slip into early next week if we encounter any unexpected technical challenges with the integration work. I'll continue to keep everyone updated as we make progress. Please let me know if you have any questions or concerns about any of this. Thanks everyone for your continued hard work and dedication to this important project!
```

✅ **Good:**
```
Customer Portal update:
✅ On track for April 5

Progress:
• Design complete (all 12 screens)
• Backend: 3 endpoints left (done by Friday)
• User testing: 8/10 completed checkout successfully

Next: QA starts Monday

Risk: Backend could slip to Monday if integration issues come up

Questions? Thread below
```

---

### Pitfall 2: Using @channel for Non-Urgent Updates

❌ **Bad:**
```
@channel Hey everyone, quick project update: making good progress on the mobile app!
```

✅ **Good:**
```
Mobile app update: Beta launches next week!

(No @channel needed - this isn't urgent or time-sensitive)
```

---

### Pitfall 3: Burying the Point

❌ **Bad:**
```
Hey team, hope everyone's week is going well. I wanted to touch base about something that came up in yesterday's meeting. We were discussing the timeline and some concerns were raised about whether we can hit the deadline. After thinking about it more and talking to a few people, I realized we might need to make some adjustments. So I think we should probably consider pushing the launch date back by about a week or so...
```

✅ **Good:**
```
Launch date change: April 5 → April 12

Why: Security review found 3 critical issues (need 7 days to fix)

Impact: Minimal - only 2 customers planned to go live that week

Will confirm April 12 by Monday.
```

---

### Pitfall 4: No Visual Formatting

❌ **Bad:**
```
Sprint update: user profile page done, payment integration 80% complete, email notifications blocked on vendor, search feature not started, mobile app in code review
```

✅ **Good:**
```
Sprint update:

✅ User profile page
🚧 Payment integration (80%)
⚠️ Email notifications (blocked on vendor)
⏸️ Search feature (not started)
🔍 Mobile app (in code review)
```

---

### Pitfall 5: Asking Questions Without Context

❌ **Bad:**
```
Anyone know about this error? It's happening in production
```

✅ **Good:**
```
Production error question:

Getting this on checkout page:
```
Error: Payment processing failed
```

Started 30 min ago. Affecting ~20% of transactions.

Where: src/payments/stripe.ts line 42
When: Only on credit card payments (not PayPal)

Anyone seen this before?
```

---

## Quick Slack Checklist

Before sending a Slack message, verify:

**Content:**
- [ ] Lead with the main point (first line)
- [ ] No padding phrases ("just wanted to...", "quick update...")
- [ ] Appropriate length (1-3 sentences for most messages)
- [ ] Use thread if detailed discussion needed

**Formatting:**
- [ ] Used bold for key terms
- [ ] Used bullets for lists
- [ ] Used emoji for status (when helpful)
- [ ] Line breaks for readability

**Audience:**
- [ ] Only use @channel/@here if urgent and relevant to all
- [ ] Mention specific people who need to respond
- [ ] Post in correct channel

**Tone:**
- [ ] Casual but professional
- [ ] No AI slop words
- [ ] Active voice
- [ ] Clear and specific

---

## Slack Etiquette Tips

### Response Times
- **Urgent:** Use @mention or DM
- **Same-day:** Regular channel message
- **When available:** Thread reply

### When to DM vs. Channel
- **DM:** One-person questions, sensitive topics, quick clarifications
- **Channel:** Anything others might benefit from seeing

### When to Start a New Thread
- Start new thread when topic changes
- Don't hijack existing threads
- Summarize long threads back to channel

### Status and Working Hours
- Set Slack status when unavailable
- Don't expect responses outside working hours
- Use scheduled send for off-hours messages

---

## Channel-Specific Guidelines

### #general or #team channels
- Team-wide updates
- Celebrations and recognition
- Important announcements
- Keep it professional

### #engineering or #product channels
- Technical discussions
- Status updates on work
- Questions about code/features
- Use threads for detailed discussions

### #random or #watercooler channels
- Casual conversation
- Memes and humor
- Non-work topics
- More relaxed tone is fine

### #incidents or #alerts channels
- Production issues only
- Fast, factual updates
- Clear severity indicators
- No chitchat

---

## Additional Resources

For more Slack examples:
- See [examples.md](examples.md) - Slack Messages section

For related communication:
- [email-guide.md](email-guide.md) for more formal asynchronous communication
- [presentation-guide.md](presentation-guide.md) for structured updates