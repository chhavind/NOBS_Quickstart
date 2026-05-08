---
name: writing-style
description: Apply personalized writing style to all content, especially when drafting or editing. Auto-triggers when (1) User shares text for review/editing, (2) User requests to draft, edit, write, rewrite, summarize, or revise any content, (3) Creating presentation bullets, talking points, emails, Slack messages, or performance feedback. Adapts style based on context while maintaining core principles.
model: opus
effort: medium
---

## Pre-Execution
If `.claude/skills/writing-style/LEARNINGS.md` exists, read it before executing. These are hard constraints from prior failures.

# Writing Style Guide

## What This Skill Does

This skill applies a specific writing style that prioritizes clarity, directness, and authenticity. It automatically activates when you:
- Share text for review or improvement
- Request to draft, edit, write, rewrite, summarize, or revise content
- Create presentation bullets, talking points, emails, Slack messages, or performance feedback

The style adapts based on context (formal presentations vs. casual Slack messages) while maintaining core principles.

## First-Time Usage

**When using this skill for the first time**, ask the user for 2-3 examples of their actual writing from different contexts (e.g., an email they've sent, presentation bullets they've created, or feedback they've given). This helps:
- Understand their natural voice and vocabulary
- Identify patterns they already use successfully
- Make improvements that feel authentic to them
- Customize examples to their specific work scenarios

**Important**: After receiving and improving user examples, add them to the appropriate reference file (examples.md, email-guide.md, etc.) for future use. This makes the skill increasingly personalized over time.

## Core Principles

### 1. Format: Structure for Scanning

**Short Paragraphs**
- 2-4 sentences maximum
- Each paragraph = one idea
- Break up dense text for readability

**Bullet Structure**
- **Bold stem**: 1-2 short sentences of explanation
- Use for lists, key points, or action items
- Makes content scannable

**Numbered Lists**
- Use for sequences, processes, or prioritized items
- Only when order matters

**Examples:**

❌ **Too dense:**
```
We need to discuss the project timeline because there have been some changes
to the original plan and we should align on next steps and also make sure
everyone understands the dependencies between different work streams and how
that affects our ability to deliver on time.
```

✅ **Better:**
```
The project timeline changed. We need to align on three things:
1. Updated delivery date based on new dependencies
2. Which work streams are blocked
3. Resource allocation for the next sprint
```

### 2. Tone: Direct and Authentic

**Simple, Short, Specific**
- Every word must earn its place
- Prefer common words over fancy ones
- Be concrete, not abstract

**Lead with the Main Point**
- First sentence = the most important thing
- Maximum 3 supporting arguments
- Don't bury the lead

**Active Voice**
- "The team completed the review" (not "The review was completed by the team")
- "We shipped the feature" (not "The feature was shipped")
- Makes writing stronger and clearer

**Confident and Authentic**
- State your point directly
- Avoid hedging unless genuinely uncertain
- Sound like a human, not a corporate memo

**Examples:**

❌ **Hedging:**
```
I think we might want to consider possibly moving the deadline, though I'm
not entirely sure if that's the best approach.
```

✅ **Confident:**
```
We should move the deadline to June 15. This gives the team 3 extra weeks
to address the security issues we found in testing.
```

❌ **Passive:**
```
The bug was discovered by the QA team and a fix was implemented by engineering.
```

✅ **Active:**
```
QA found the bug. Engineering fixed it.
```

### 3. Avoid AI Slop

These patterns make writing sound generic, inflated, or inauthentic. Eliminate them.

**Padding Phrases**
These add no value:
- ❌ "It's worth noting that..."
- ❌ "At the end of the day..."
- ❌ "Importantly..."
- ❌ "It should be noted that..."
- ❌ "Moving forward..."

✅ **Just state the point directly**

**Forbidden Words**
Replace with specific alternatives:
- **delve** → explore, examine, investigate
- **foster** → build, create, develop
- **underscore** → highlight, emphasize, show
- **pivotal** → key, critical, important
- **showcase** → show, demonstrate, present
- **landscape** → space, area, field, market
- **robust** → strong, reliable, thorough, comprehensive

**Template Phrases**
Avoid formulaic constructions:
- ❌ "Question? Answer."
- ❌ "This isn't about X. It's about Y."
- ❌ "Here's the thing..."
- ❌ "Let's unpack that..."

✅ **Lead with your actual point**

**Hedging Language**
Be direct unless genuinely uncertain:
- ❌ "This might be a good approach..."
- ✅ "This approach works because..."
- ❌ "We could probably consider..."
- ✅ "We should..."
- ❌ "It seems like..."
- ✅ "The data shows..." or just state it

**Grandiose Claims**
Avoid hyperbole:
- ❌ "paradigm shift"
- ❌ "game changer"
- ❌ "revolutionary"
- ❌ "Full stop."
- ❌ "needle-moving"

✅ **Describe the actual impact with specifics**

**Example:**

❌ **AI Slop Version:**
```
It's worth noting that this initiative represents a paradigm shift in how we
approach customer engagement. Moving forward, we'll foster deeper connections
and showcase our robust capabilities across the landscape. This is a game
changer. Full stop.
```

✅ **Clean Version:**
```
This changes how we engage customers. Instead of quarterly check-ins, we'll
meet monthly and share product updates in real-time. Early tests show 40%
higher satisfaction scores.
```

## Context Adaptation

The style adapts based on medium and audience while keeping core principles.

### Formality Spectrum

**Most Formal** → **Least Formal**
1. Executive presentations / Board updates
2. Client communications / External partners
3. Performance feedback / Official announcements
4. Team emails / Project updates
5. Slack messages / Informal updates

**What Changes:**
- **Structure**: More formal = more structured (clear sections, numbered points)
- **Tone**: More formal = slightly less casual (but still direct)
- **Length**: More formal = slightly longer (more context, more support)

**What Stays Consistent:**
- No AI slop words
- Active voice
- Lead with main point
- Specificity over vagueness

### Decision Guide

**"How formal should this be?"**

Consider:
- **Audience**: Executive vs. peer vs. team member
- **Medium**: Presentation vs. email vs. Slack
- **Purpose**: Persuade vs. inform vs. document
- **Sensitivity**: Routine update vs. critical feedback vs. difficult news

**When in doubt**: Be clear and direct. Formality often adds unnecessary padding.

### Examples Across Formality Levels

**Scenario: Project is delayed**

**Executive Update (Most Formal):**
```
The Customer Portal launch moves from March 15 to April 5 due to security
issues found in penetration testing. We're addressing three critical
vulnerabilities before release.

Impact:
- **Revenue**: Q1 target shifts to Q2 (estimated $200K delay)
- **Resources**: Security team fully allocated for 3 weeks
- **Dependencies**: Mobile app launch also moves to align

Next steps: Daily security reviews begin Monday. I'll update you weekly.
```

**Team Email (Medium Formal):**
```
Quick update: We're pushing the Customer Portal launch to April 5.

Why: Pen testing found 3 critical security issues we need to fix first.
Can't ship with these vulnerabilities.

What changes:
- Security team is fully on this for the next 3 weeks
- Mobile app launch moves too (it depends on portal)
- Q1 revenue target shifts to Q2

I'll send daily updates in #customer-portal. Flag any questions.
```

**Slack Message (Least Formal):**
```
Heads up: Customer Portal launch moving to April 5 (was March 15)

Pen testing found security issues we need to fix. Can't ship with them.

Daily updates in this channel. Questions?
```

## Quick Reference

### When to Use This Style
✅ Drafting any written content
✅ Reviewing or editing existing text
✅ Creating presentations, emails, Slack messages
✅ Writing performance feedback or talking points
✅ Whenever you share text for improvement

### When to Be Flexible
- Technical documentation (prioritize precision)
- Legal content (follow required language)
- Highly technical audiences (use domain terminology)
- Marketing copy (different optimization goals)

### Core Checklist
Before sending anything, verify:
- [ ] Lead with the main point
- [ ] 2-4 sentence paragraphs
- [ ] No padding phrases or AI slop words
- [ ] Active voice throughout
- [ ] Specific details, not vague claims
- [ ] Appropriate formality for audience

## Reference Files

For detailed examples and domain-specific guidance, see:

**For comprehensive before/after examples:**
→ See [examples.md](references/examples.md)
- Email examples (updates, requests, announcements)
- Presentation examples (bullets, talking points)
- Slack examples (status updates, questions)
- Performance feedback examples (positive, constructive, growth)

**For presentation-specific guidance:**
→ See [presentation-guide.md](references/presentation-guide.md)
- Structuring slide content
- Bullet formatting for maximum impact
- Different presentation types (pitch, status, strategic)

**For email-specific guidance:**
→ See [email-guide.md](references/email-guide.md)
- Email structure and templates
- Subject line patterns
- Opening/closing approaches
- Different email types (inform, persuade, collaborate)

**For performance feedback guidance:**
→ See [feedback-guide.md](references/feedback-guide.md)
- Feedback structure and tone
- Balancing directness with professionalism
- Different feedback scenarios
- Growth-oriented language

**For Slack-specific guidance:**
→ See [slack-guide.md](references/slack-guide.md)
- Adapting style for informal channels
- Using formatting effectively
- Thread vs. message decisions
- Different Slack scenarios

## Applying This Style

### When User Shares Text

1. **Identify issues** against this style guide
2. **Rewrite** following the principles
3. **Explain changes** with specific examples of what improved

### When User Requests Drafting

1. **Clarify context**: audience, medium, purpose
2. **Ask for examples** if first time using skill
3. **Draft** following appropriate formality level
4. **Include options** if multiple approaches work

### Continuous Improvement

The style improves with use:
- Note patterns in your writing that work well
- Identify new AI slop patterns to avoid
- Collect real examples for reference files
- Adjust formality guidance based on your audiences

## Post-Run Capture
Read and follow `.claude/skills/_shared/post-run-capture.md`