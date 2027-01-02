# WAI-024 — Design Human–AI Handoffs

**Module:** M5 — Build Reliable Workflows  
**Content status:** Draft narration; architecture pre-review complete; author approval pending.  
**Artwork status:** Visual plan and brief drafted; no artwork generated.  
**Primary capabilities:** C07 Design workflows; C09 Domain judgement; C10 Responsible practice.  
**Task families:** T03, T05, T09, T12 and T14.  
**Prerequisite:** WAI-023 From One Task to a Workflow.  
**Related topics:** WAI-025, WAI-026, WAI-027, WAI-033, WAI-038.

### Learner need

When AI is inserted into a process, people may assume that someone else checks the output or that the system can take the next action. Unclear handoffs create missed checks, duplicated work and unowned decisions.

### Observable learning outcome

Given a simple workflow, the learner can specify what information moves to AI, what output returns, who reviews it, who approves the next action and what happens when the output is incomplete or uncertain.

### Core message

A reliable human–AI workflow makes every handoff, review, decision and exception owner visible.

### Scope and boundary

This note defines handoffs and responsibility. It does not teach full workflow mapping (WAI-023), repeated-work standardisation (WAI-025), automation controls (WAI-026) or recovery design (WAI-027). A handoff map is not a substitute for organisational permissions or policy.

### Draft narration

A workflow is made of connected steps. When AI is added, information and work move between people, systems and the AI tool. Each transfer is a **handoff**. If nobody knows who checks the result or who is allowed to act on it, the workflow can become less reliable even if the AI output looks useful.

For every handoff, make four things clear: what is being sent; what result is expected; who checks the result; and who is responsible for the next action. Also decide what happens when the input is missing, the output is uncertain or the tool is unavailable.

**In practice:** A small business receives customer orders through several channels. A worker records the order in an approved system. AI may help turn a permitted order note into a structured draft, but a named worker checks the item, quantity and delivery details against the original request. An authorised person confirms stock and any unusual request before the order is accepted. If information is missing, the order returns to the worker for clarification rather than being guessed by the system.

The map should show the difference between preparing information and approving an action. AI may draft, classify or organise information, but that does not automatically give it authority to commit the business, change a customer record or make an exception decision. The person who approves the action must have the right knowledge and authority.

A handoff also needs a return route. If a check fails, the work should go to a person who can resolve the issue. If the AI tool is unavailable, the business should know how to continue without it. If an error is found later, the process should make it possible to identify what happened and correct the record.

Do not add AI to every step. Sometimes a simple checklist or existing system is safer and easier. Start with a clear process and add AI only where it provides a useful, controlled contribution.

**Remember:** Every handoff needs an owner, a check and a next step. Never let responsibility disappear between a person and a tool.

### Practice and assessment

Draw a three-step process for handling a service request. Add one AI-supported step. Label what enters, what returns, who checks, who approves and where an uncertain case goes. Then describe how the work continues if AI is unavailable.

**Success evidence:** No action or exception is left without a named human owner.

### Evidence

This is a workflow-design recommendation grounded in the project's human-accountability and control principles. It is not a prescribed enterprise architecture or legal standard.

### Visual teaching plan

- **Central visual message:** Work crosses boundaries between person, AI and person; each handoff needs an input, output, reviewer and accountable next actor.
- **At-a-glance learning:** A swimlane makes roles and transfers visible and shows a return/escalation route.
- **Chosen form:** Human–AI swimlane / handoff map.
- **Reading path:** Request arrives → human prepares permitted input → AI produces draft → human checks → authorised person acts; uncertainty returns to a human route.
- **Essential elements:** Human/request owner lane; AI lane; authorised reviewer/decision-maker lane; input/output labels; review gate; exception route; fallback route.
- **Must not imply:** That AI approves or owns consequential action; that all human review is interchangeable; that an unqualified reviewer is sufficient; that a workflow map grants permissions.
- **Density:** Moderate. Use one small-business example and no more than five stages.
- **Accessibility:** Lanes must be labelled in text and differentiated by borders/position as well as colour.
- **Composition rationale:** Swimlanes directly reveal ownership and transfer across roles.

### Visual-to-narration map

| Region | What the reader sees | What it teaches | Narration support | Text-only nuance |
|---|---|---|---|---|
| Request | Customer request enters workflow | Work begins with a defined input | Opening | Inputs must be permitted |
| AI lane | AI prepares structured draft | AI performs a bounded contribution | Business example | No authority to commit the business |
| Human check | Worker compares details with original | Output is reviewed before action | Handoff explanation | Reviewer needs relevant knowledge |
| Approval/action | Authorised person confirms next step | Human ownership remains visible | Authority paragraph | Role permissions/policy still apply |
| Exception/fallback | Missing info returns; tool outage has manual route | Workflow must recover safely | Closing paragraphs | Detailed recovery is WAI-027 |

### Artwork-brief draft

**Title:** Design Human–AI Handoffs  
**Topic label:** WAI-024  
**Purpose:** Make transfer, review and accountability visible.  
**Format:** Landscape 16:9.  
**Composition:** Three labelled horizontal swimlanes: “Person handling request”, “AI tool”, “Authorised reviewer”. Use a left-to-right sequence with a return path for missing/uncertain information and a separate manual fallback marker.  
**Exact labels:** “Request”; “Permitted input”; “AI draft”; “Check against original”; “Approve next action”; “Clarify / escalate”; “Manual fallback”; “Accountable person”.  
**Required relationships:** AI draft returns to a human; reviewer checks before authorised action; uncertain cases return to a person; no direct AI-to-final-approval arrow.  
**Example:** Small business order administration; synthetic order details only.  
**Avoid:** AI holding a manager badge, robot signing approval, invisible responsibility, excessive process boxes or decorative arrows.  
**Alt-text intent:** Describe the lanes, the AI-supported draft, human check, approval point and exception route.  
**Acceptance criteria:** A learner can point to who provides input, who checks output, who approves action and what happens when the process fails.

---
