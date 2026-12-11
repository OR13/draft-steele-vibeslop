---
title: "Vibeslop Confessions"
category: info

docname: draft-steele-vibeslop-latest
submissiontype: IETF  # also: "independent", "editorial", "IAB", or "IRTF"
number:
date:
consensus: true
v: 3
# area: AREA
# workgroup: WG Working Group
keyword:
 - artificial intelligence
 - agents
 - large language models
venue:
#  group: WG
#  type: Working Group
#  mail: WG@example.com
#  arch: https://example.com/WG
  github: "OR13/draft-steele-vibeslop"
  latest: "https://OR13.github.io/draft-steele-vibeslop/draft-steele-vibeslop.html"

author:
 -
    fullname: "Orie Steele"
    organization: Tradeverifyd
    email: "orie@or13.io"
 -
    fullname: "Michael Lavelle"
    organization: Tradeverifyd
    email: "michael.lavelle@tradeverifyd.com"

normative:

informative:
  MCP:
    title: "Model Context Protocol"
    target: https://modelcontextprotocol.io
    author:
      - org: Anthropic
    date: false
  MCP-SERVERS:
    title: "Model Context Protocol servers: filesystem"
    target: https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem
    author:
      - org: Model Context Protocol
    date: false
  MCP-PLAYWRIGHT:
    title: "Playwright MCP"
    target: https://github.com/microsoft/playwright-mcp
    author:
      - org: Microsoft
    date: false
  MCP-GITHUB:
    title: "GitHub MCP Server"
    target: https://github.com/github/github-mcp-server
    author:
      - org: GitHub
    date: false
  MCP-DIRECTORY:
    title: "Top 10 Most Popular MCP Servers in 2026"
    target: https://mcp.directory/blog/top-10-most-popular-mcp-servers
    author:
      - org: MCP.Directory
    date: 2026
  EFFECTIVE-AGENTS:
    title: "Building Effective Agents"
    target: https://www.anthropic.com/engineering/building-effective-agents
    author:
      - org: Anthropic
    date: 2024
  OUTCOMES:
    title: "Managed Agents: Define outcomes"
    target: https://platform.claude.com/docs/en/managed-agents/define-outcomes
    author:
      - org: Anthropic
    date: false
  ADK:
    title: "Agent Development Kit: Sequential agents"
    target: https://adk.dev/agents/workflow-agents/sequential-agents/
    author:
      - org: Google
    date: false
  ADK-EVAL:
    title: "Agent Development Kit: Evaluating agents"
    target: https://adk.dev/evaluate/
    author:
      - org: Google
    date: false
  A2A:
    title: "Agent2Agent (A2A) Protocol Specification"
    target: https://a2a-protocol.org/latest/specification/
    author:
      - org: A2A Project
    date: false
  SPEC-KIT:
    title: "Spec Kit"
    target: https://github.com/github/spec-kit
    author:
      - org: GitHub
    date: false
  SHAPE-UP:
    title: "Shape Up: Stop Running in Circles and Ship Work that Matters"
    target: https://basecamp.com/shapeup
    author:
      - name: Ryan Singer
    date: 2019
  JTBD:
    title: "Know Your Customers' Jobs to Be Done"
    target: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done
    author:
      - name: Clayton M. Christensen
      - name: Taddy Hall
      - name: Karen Dillon
      - name: David S. Duncan
    date: 2016
  INSIGHTS-DISCOVERY:
    title: "Insights Discovery"
    target: https://www.insights.com/products/insights-discovery/
    author:
      - org: The Insights Group Ltd.
    date: false
  MBTI:
    title: "The Myers-Briggs Type Indicator (MBTI)"
    target: https://www.themyersbriggs.com/en-US/Products-and-Services/Myers-Briggs
    author:
      - org: The Myers-Briggs Company
    date: false
  DISC:
    title: "Emotions of Normal People"
    author:
      - name: William Moulton Marston
    date: 1928
  DDD:
    title: "Domain-Driven Design: Tackling Complexity in the Heart of Software"
    author:
      - name: Eric Evans
    date: 2003
  WORKSLOP:
    title: 'AI-Generated "Workslop" Is Destroying Productivity'
    target: https://hbr.org/2025/09/ai-generated-workslop-is-destroying-productivity
    author:
      - org: Harvard Business Review
    date: 2025
  CLAUDE-OPUS:
    title: "Claude Opus"
    target: https://www.anthropic.com/claude
    author:
      - org: Anthropic
    date: false
  CLAUDE-CODE:
    title: "Claude Code"
    target: https://www.anthropic.com/claude-code
    author:
      - org: Anthropic
    date: false
  CLAUDE-CODE-LOOP:
    title: "How Claude Code works"
    target: https://code.claude.com/docs/en/how-claude-code-works
    author:
      - org: Anthropic
    date: false
  ANTIGRAVITY:
    title: "Google Antigravity: Get started"
    target: https://antigravity.google/docs/getting-started?tab=cli
    author:
      - org: Google
    date: false
  GROK-BOT:
    title: "Introducing Grok Bot"
    target: https://x.ai/news/introducing-grok-bot
    author:
      - org: xAI
    date: 2026-08-11
  DOTS:
    title: "Introducing dots"
    target: https://openai.com/index/introducing-dots/
    author:
      - org: OpenAI
    date: 2026-09-29
  GPT-TERRA:
    title: "GPT"
    target: https://openai.com
    author:
      - org: OpenAI
    date: false
  CODEX-CLI:
    title: "Codex CLI"
    target: https://github.com/openai/codex
    author:
      - org: OpenAI
    date: false

  GARMISCH:
    title: "Software Engineering: Report of a conference sponsored by the NATO Science Committee, Garmisch, Germany, 7th to 11th October 1968"
    target: https://homepages.cs.ncl.ac.uk/brian.randell/NATO/nato1968.PDF
    author:
      - name: Peter Naur
        role: editor
      - name: Brian Randell
        role: editor
    date: 1969
  SOFTWARE-FACTORIES:
    title: "Software Factories: Assembling Applications with Patterns, Models, Frameworks, and Tools"
    target: https://www.softwarefactories.com/TheBook.html
    author:
      - name: Jack Greenfield
      - name: Keith Short
    date: 2004
  SPOTIFY-FLEET:
    title: "Coding Is No Longer the Constraint: Scaling Developer Experience to Teams and Agents at Spotify"
    target: https://engineering.atspotify.com/2026/6/code-with-claude-coding-is-no-longer-the-constraint
    author:
      - org: Spotify Engineering
    date: 2026
  STRONGDM-FACTORY:
    title: "Software Factories And The Agentic Moment"
    target: https://factory.strongdm.ai/
    author:
      - name: Justin McCarthy
    date: 2026
  LIGHT-DARK:
    title: "Software Factories, Light and Dark"
    target: https://addyosmani.com/blog/software-factories/
    author:
      - name: Addy Osmani
    date: 2026

...

--- abstract

Artificial Intelligence (AI) Agents introduce new practices and operational risks in software
product delivery.  This document defines terminology for these practices,
describes observed techniques, and relates them to established concepts
in the Internet community.  It records current experience; the practices
and tools described are expected to change.

--- middle

# Introduction

This document records experience from interviews with practitioners
building software with AI Agents and from direct experimentation.  It
defines terms for observed practices and relates them to established
concepts in the Internet community.

The accounts describe both successful and unsuccessful practices.  They
are observations, not evidence of industry consensus.  The document does
not define a product delivery standard.  Normative language, particularly
in the Security Considerations, expresses guidance for the practices
described here.

The terminology and techniques reflect experience at the time of writing
and may change as tools and practices evolve.

# Terminology {#terminology}

{::boilerplate bcp14-tagged}

Large Language Model (LLM):
: A machine learning model, typically based on the transformer
  architecture and trained on large text corpora, that generates text by
  predicting subsequent tokens from a given context. In this document an
  LLM is treated as the underlying inference component that an Agent
  uses to reason and produce output.

Token:
: A unit of text processed by an LLM, typically a word fragment. Context
  window size and model throughput are measured in Tokens. Token
  consumption is also used to account for remote model service costs.

Prompt:
: The input provided to an LLM to elicit a response. A Prompt may
  include instructions, context, examples, and prior conversation, and
  may be composed from multiple sources such as a system message,
  developer instructions, and end-user input.

Context:
: The full set of information available to an LLM at inference time,
  bounded by a finite context window. Context includes the Prompt along
  with any retrieved documents, tool results, and accumulated history.
  Context engineering is the practice of deciding what information to
  include, exclude, order, or compress so that the most relevant
  information is available within the context window.

Context Rot:
: Degradation of Context as superseded instructions, outdated results,
  and irrelevant history accumulate. Removing or updating stale material
  preserves capacity for current information and reduces errors.

Context Pollution:
: The inclusion of inappropriate, incorrect, or irrelevant material in
  Context. Agents and humans can introduce such material through
  retrieval or input. It can mislead subsequent reasoning. Context
  Pollution concerns inappropriate content; Context Rot concerns stale
  content.

Agent:
: A software system that uses one or more LLMs to pursue a goal by
  interpreting instructions, invoking tools, and acting over multiple
  steps. An Agent may operate autonomously or under human supervision,
  and maintains state across the steps it takes.

Agent Reasoning:
: The intermediate deliberation an Agent produces while deciding what to
  do, distinct from its final answer or action. Reasoning may take the
  form of explicit intermediate tokens in which the Agent works through
  a problem, plans a sequence of steps, or weighs alternatives before
  invoking a Tool. Reasoning is recorded in the Trajectory and can be
  inspected to understand or debug why an Agent behaved as it did,
  though it is not guaranteed to be a faithful account of the LLM's
  internal computation.

Agent Session:
: A single running instance of an Agent working toward a Task, with its
  own Context, Trajectory, and accumulated state. An Agent Session
  begins when an Agent is given a Task and ends when the work is
  complete or otherwise terminated. Multiple Agent Sessions may run in
  parallel, each progressing independent work.

Persistent Agent:
: An Agent with an ongoing delegated responsibility that survives an
  individual Task or Agent Session. Durable state and an activation
  mechanism allow it to continue or initiate authorized work between
  human interactions. It may use multiple short-lived Agent Sessions;
  persistence does not require a continuously running LLM invocation.

Ephemeral Agent Session:
: An Agent Session created for a bounded Task and terminated when that
  Task completes or reaches another stopping condition. Its artifacts,
  Trajectory, and selected state may outlive the session. Either a human
  or another system, including a Persistent Agent, may initiate it.

Agent Team:
: A set of Agent Sessions that collaborate on related Tasks, typically
  coordinated by a Management Session. Members receive specialized Tasks
  and focused sets of Tools and Knowledge Base access, and exchange work
  and results. Specialization reduces the Context and tool-selection
  burden of assigning all capabilities to one Agent.

Knowledge Base:
: The full set of information made accessible to an Agent Session
  through the tools and Context available to it. A Knowledge Base may
  include files, databases, search indexes, and remote services
  reachable via tools, as well as whatever is present in the Context
  window. It defines the boundary of what an Agent Session can know or
  retrieve while working on a Task.

Agent Tool:
: A discrete capability an Agent can invoke to observe or act upon
  something outside the LLM, such as reading a file, querying a service,
  or executing a command. A Tool is described to the Agent by its name,
  its inputs, and the results it returns, so that the LLM can decide
  when and how to call it during the Loop. Tools are the primary means
  by which an Agent extends its Knowledge Base and effects change.

Model Context Protocol (MCP):
: A protocol through which an Agent Harness can access Agent Tools
  provided by separate processes {{MCP}}. An MCP client in the Harness
  connects to servers that advertise tools. The client exposes those
  tools alongside the Harness's built-in tools. Server configuration
  determines the external information and actions available to the Agent
  and introduces the supply-chain considerations in {{supply-chain}}.

Session Identifier:
: An identifier assigned when an Agent Session begins and recorded with
  its Trajectory. It associates an incrementally recorded Trajectory
  with its originating session for inspection, replay, and aggregation
  of Evals across sessions.

Agent Skill:
: A reusable package of instructions, and optionally supporting
  resources, that equips an Agent to carry out a particular class of
  Tasks. A Skill is loaded into Context when it is relevant, guiding how
  the Agent uses its Tools and Knowledge Base without changing the
  underlying LLM. Whereas a Tool provides a capability to act, a Skill
  provides the procedure and judgment for applying capabilities to a
  kind of work.

Task:
: A unit of work assigned to an Agent, expressed as a goal to be
  achieved rather than a fixed sequence of operations. A Task defines
  the intended outcome and any constraints, and is carried out by the
  Agent over one or more steps recorded in a Trajectory.

Spec:
: A durable, human-readable description of intended behavior, including
  requirements, constraints, and acceptance criteria. A Spec is authored
  before implementation, supplied as Context, and reviewed and versioned
  as work evolves. It provides the authoritative basis for
  implementation and evaluation across Agent Sessions.

Spec Driven Development:
: A development methodology in which humans maintain a Spec and an Agent
  derives the implementation from it. Tools such as spec-kit
  {{SPEC-KIT}} organize the work into ordered phases: establish
  principles, specify requirements, clarify ambiguities, plan
  implementation, decompose Tasks, and implement them. Each phase
  produces a version- controlled artifact for review before the next
  phase. Changes are applied to the Spec and propagated to the
  implementation.

Domain Driven Design (DDD):
: An approach to software development, described by Evans {{DDD}}, that
  places a model of the business domain at the center of the software
  and aligns the software's structure and language with that model. Its
  practices -- notably a Ubiquitous Language and explicit Bounded
  Contexts -- are used in this document to reason about how humans and
  Agents come to share a precise, common understanding of the domain
  they work in.

Ubiquitous Language:
: In Domain Driven Design, a shared domain vocabulary used by domain
  experts and expressed in software. In agentic delivery, it also
  provides consistent terms for Prompts, Specs, and Context. Ambiguity
  or drift in this vocabulary can cause divergent Agent behavior.

Bounded Context:
: In Domain Driven Design, a boundary within which a domain model and
  its Ubiquitous Language are internally consistent. Terms may have
  different meanings across Bounded Contexts, so interactions require
  explicit translation. A Bounded Context defines the vocabulary
  available to an Agent or specialized part of an Agent Team.

Loop:
: The iterative cycle by which an Agent makes progress on a Task:
  assembling Context, invoking an LLM, acting on the result (for example
  by calling a tool), observing the outcome, and repeating until a
  stopping condition is met. Loop engineering is the practice of
  designing this cycle -- including its stopping conditions, error
  handling, and how Context is updated between iterations -- to produce
  reliable Agent behavior.

Agent Harness:
: The runtime that hosts an Agent Session and turns an LLM into an
  Agent. The Agent Harness drives the Loop, assembles and maintains the
  Context passed to the LLM, exposes the Agent Tools and loads the Agent
  Skills available to the session, mediates access to the Knowledge
  Base, and records the Trajectory. It also enforces operational
  concerns such as permissions, stopping conditions, and error handling.
  The same LLM placed in different Agent Harnesses yields Agents with
  different capabilities and behavior; a Management Session and the
  worker sessions it coordinates may each run in their own harness.

Software Factory:
: In this document, a repeatable software delivery system in which
  coding Agents do most of the implementation. The system takes a stream
  of specified work and coordinates execution, verification, release,
  and feedback. An Agent Harness runs an individual Agent Session;
  the factory governs how work moves between sessions and into delivery.
  See {{software-factory}}.

Hook:
: A configured callback that an Agent Harness runs at a defined point in
  an Agent Session, such as before or after an Agent Tool invocation.
  Hooks can inspect events, record activity, or apply policy checks.
  A Hook can prevent an action only when the Harness invokes it before
  the action and enforces its decision; a notification or logging Hook
  alone does not enforce an authority boundary.

Sandboxing:
: Restricting an Agent's execution environment through controls enforced
  outside the LLM, such as operating-system or container restrictions on
  filesystem access, network access, and process execution. Sandboxing
  limits the resources and effects available to the Agent and its Tools,
  including when the Agent follows an unsafe instruction. Its protection
  depends on the configured boundaries and which actions they cover.

Trajectory:
: The ordered sequence of inputs, model outputs, tool invocations, and
  observations produced while an Agent works toward a goal. A Trajectory
  is the primary record used to inspect, replay, or evaluate an Agent's
  behavior.

Eval:
: A repeatable procedure for measuring the behavior of an LLM or Agent
  against a defined set of inputs and expected outcomes. Evals are used
  to assess quality, detect regressions, and compare alternative models
  or Agent configurations.

Shared Message Bus:
: A communications channel used by humans and Agents to collaborate on
  Tasks, such as Internet Relay Chat (IRC), Slack, or Microsoft Teams.
  Participants share messages in an existing organizational venue.
  Message volume can cause alert fatigue and reduce attention to decisions
  requiring human judgment.

Proxy Dictation:
: A communication pattern in which a participant addresses another
  party's Agent using terse, imperative language. Human observers on a
  Shared Message Bus may interpret this language as discourteous even
  when it is directed only at the Agent.

Issue Tracker:
: A system that records work to be done as a set of issues, each
  describing a Task and its status. Issues can be assigned to a specific
  person or Agent, which establishes ownership and prevents double work
  when several participants might otherwise act on the same Task.
  Whereas a Shared Message Bus broadcasts every message to every
  participant, an Issue Tracker directs work to an assigned owner; the
  two are often used together, with Shared Message Bus messages
  referencing issues and updates to issues announced on the Shared
  Message Bus.

Context Farming:
: The process of engineering ways to extract feedback, review, and
  criticism from humans without overwhelming them. Context Farming seeks
  to gather the human judgment an Agent needs while respecting the
  limits of human attention, for example by batching requests,
  summarizing what is at stake, and asking for input only at the points
  where it changes the outcome. It is a countermeasure to the alert
  fatigue that arises on a Shared Message Bus.

Design Review Link:
: A URL surfaced to a human to facilitate Context Farming. A Design
  Review Link presents the artifact under consideration -- such as a
  rendered document, a proposed change, or a running interface -- in a
  form the human can inspect and respond to, so that their feedback can
  be captured and fed back into an Agent Session's Context with minimal
  disruption.

Walkthrough:
: A structured Context Farming technique in which a driver and a
  navigator collaborate to elicit feedback from humans by completing a
  set of well-defined steps in an application while commenting on the
  quality of the product experience. The driver performs the steps and
  the navigator observes and narrates, and the running commentary --
  what worked, what was confusing, what should change -- becomes Context
  that is fed back into subsequent Agent Sessions. A Walkthrough is
  often initiated from a Design Review Link so that the steps are
  exercised against the actual artifact under review.

Management Session:
: An Agent Session that coordinates worker Agent Sessions on behalf of a
  human. It decomposes work into Tasks, assigns issues, dispatches
  parallel work, tracks progress, and integrates results. It may
  communicate with humans and Agents over a Shared Message Bus.

Product Development Wheel:
: An iterative model of product development in which discovery,
  definition, design, delivery, and learning repeat. Findings from a
  delivered product inform subsequent development cycles.

Jobs to Be Done:
: A framework that organizes product design and prioritization around
  the outcome a customer seeks in a particular circumstance {{JTBD}}.

Shape Up:
: A product development framework articulated by Basecamp {{SHAPE-UP}}
  that organizes work into fixed-length cycles with variable scope. Work
  is shaped at an appropriate level of abstraction before it is
  committed to; an appetite -- how much time the work is worth -- is set
  in place of an estimate; responsible parties then bet on shaped work
  and are given full responsibility to deliver it within the fixed time.
  Shape Up is cited here as one concrete, well-documented methodology
  for scoping and committing to product work.

Iteration (Sprint):
: A fixed-length cycle of product delivery work, also commonly called a
  sprint, at the end of which progress is reviewed and the next cycle is
  planned. An Iteration gives the organization a regular cadence for
  planning, delivering, and measuring work, and in this document it is
  the natural interval over which the cost of agentic delivery,
  including Token consumption, is aggregated.

Psychometric Profile:
: A structured description of disposition, communication style, and
  preferences derived from a standardized instrument. Examples include
  Insights Discovery {{INSIGHTS-DISCOVERY}}, the Myers-Briggs Type
  Indicator {{MBTI}}, and profiles based on the dominance, inducement,
  submission, and compliance (DISC) model {{DISC}}. In the practices
  described here, profiles inform how work and Context are presented to
  human participants.

Technical Debt:
: The accumulated cost of earlier shortcuts, omissions, or unreviewed
  output that makes later change slower, riskier, or more expensive.
  Agents can add Technical Debt faster than people can review it,
  because generation costs less than reading and integration.

Guardrail:
: A check, constraint, or procedure that keeps Agent output within
  defined quality, safety, or authority limits. A Guardrail is
  enforced outside the LLM, for example by an Eval, a Hook, a review
  requirement, or Sandboxing, and does not rely on the Agent's
  compliance.

Vibeslop:
: Output generated quickly by an Agent from loosely specified intent.
  The term can describe either inadequate output presented as finished
  work or a preliminary artifact used to elicit feedback through Context
  Farming. Its value depends on whether the task requires a rapid
  proposal or a precise, complete result.

# Scope

This document covers software product delivery: design, implementation,
release, and the roles described in {{roles}}.  Other organizational
functions, including executive decision-making and sales, are out of
scope because their objectives, evidence, and tolerance for error differ.

# Agent Lifetimes and Delegation {#agent-lifetimes}

Persistence, activation, and human supervision describe different
properties of an Agent deployment. "Always-on" describes availability
and continuity of responsibility; it does not imply continuous model
execution, unlimited authority, or an absence of human review. Both
persistent and ephemeral patterns use an Agent Harness to drive the
Loop and enforce operational boundaries.

## Human-Initiated Tasks

In an interactive workflow, a human starts a session, supplies a Task,
steers the work, and reviews its result. Interactive use of Claude Code
{{CLAUDE-CODE-LOOP}} and Google Antigravity's `agy` command-line interface
{{ANTIGRAVITY}} illustrates this pattern. The Agent can select tools and
carry out many steps without a new prompt for every step. Human-driven
therefore describes who initiates and directs the work, rather than
requiring a human to choose every action.

An ephemeral worker might receive "fix this failing test and prepare a
patch", produce the patch, and stop. Saved instructions, files, and
conversation history can support a later session without assigning the
worker an ongoing duty to look for new failures. A session that runs for
hours or can be resumed is not, for those reasons alone, a Persistent
Agent.

## Ongoing Delegation

A Persistent Agent retains an ongoing responsibility, such as "monitor
this project's test failures and prepare fixes within these limits".
An activation mechanism, such as a schedule, incoming message, or event
subscription, can initiate further work without a fresh human request
for each Task. Grok Bot {{GROK-BOT}} and dots {{DOTS}} are examples of
products presented as always-on agents that continue delegated work
between conversations. These examples describe operating patterns, not
fixed classifications of every mode a product supports.

The persistent service can wait while idle, resume saved work, or launch
an Ephemeral Agent Session for each failure. Its durable state may
include its assigned responsibility, prior outcomes, pending work, and
references to relevant artifacts. This state need not fit in one Context
window. A stable identity can associate successive sessions with the
same delegated role, while each session retains its own Session
Identifier and Trajectory.

## Describing a Deployment

"Harness-driven" is not an alternative to "persistent": the Harness
executes the Loop in both patterns. Likewise, persistence does not
remove human responsibility, and ephemeral execution does not guarantee
human supervision. A scheduler can start an ephemeral worker without a
human present; a Persistent Agent can require approval before acting.
A coding harness can participate in either pattern when combined with
appropriate scheduling, durable state, and controls.

Teams should describe these properties separately:

- Lifetime: what ends a session, and whether a delegated responsibility
  remains after it ends.
- Activation: whether a human request, schedule, external event, or
  another Agent starts work.
- Continuity: what identity, instructions, artifacts, and pending work
  survive, and how stale state is corrected.
- Authority: which actions are preauthorized, which require approval,
  and who can change or revoke that authority.
- Termination: how to stop current work and disable future activation.

For ongoing delegation, managers should define an owner, a bounded
scope, resource budgets, escalation conditions, and a review cadence.
Stopping one worker session is insufficient if a scheduler can start
another. Revocation should cover future activation and delegated
access, as well as active sessions. Audit records should connect each
activation and resulting session to the responsibility and authority
under which it ran. The identity guidance in {{intuitive-security}} and
authority boundaries in {{scope-management}} apply across these
lifetimes.

# Evolving Roles in Agentic Product Delivery {#roles}

Agentic product delivery shifts human effort toward specifying intent,
gathering Context, and reviewing Agent output.  Each role may use Agent
Teams, Walkthroughs, and Management Sessions.  This section describes the
responsibilities of established roles under these practices.

A shared Ubiquitous Language {{DDD}} provides consistent terms for Specs,
Prompts, and Context.  Bounded Contexts define where those terms apply;
work that crosses a boundary requires explicit translation.

## Product Manager

The Product Manager authors and maintains Specs, prioritizes outcomes,
and gathers human judgment through Context Farming.  Jobs to Be Done
relates requirements to customer outcomes.  Preliminary artifacts can
elicit feedback before detailed implementation.  The Product Manager
maintains consistency between the Spec's vocabulary and customer goals.

## Design Manager

The Design Manager specifies design intent and evaluates generated
interfaces through Design Review Links and Walkthroughs.  Feedback becomes
Context for subsequent Agent Sessions.  The role maintains Evals for
experience quality and reviews output for usability and consistency with
the intended design.

## Account Manager

The Account Manager translates customer goals and feedback into Specs and
manages expectations about delivery status.  On a Shared Message Bus, the
role coordinates customer participants, delivery teams, and their Agents,
and distinguishes preliminary artifacts from completed work.  This
requires reconciling customer terminology with the team's Ubiquitous
Language.

## Engineering Manager

The Engineering Manager maintains the domain model, Ubiquitous Language,
and Bounded Contexts expressed in Specs and code.  These define consistent
terms and boundaries for specialized Agent Sessions.

The role also maintains Agent Tools and Agent Skills, configures the
Agent Harness and Loop, develops Evals, reviews Trajectories, and manages
Context Rot and Context Pollution.  It defines how information and terms
are translated between Bounded Contexts.

## Operations Manager

The Operations Manager provisions and monitors the systems used for
agentic delivery.  Usage records associate humans with the Agents and
models they invoke.

The role measures Token consumption and cost per Iteration, feature,
Spec, or Agent Team.  Delivery cost includes the Issue Tracker, Shared
Message Bus, and remote model services as well as Token consumption.

## Security Manager

All roles make security-relevant decisions and require appropriate
training.  The Security Manager maintains identity and access management
for humans and Agents, including credential issuance, scoping, rotation,
and revocation.

The role defines and automates access policies, applies least privilege,
and confines Agent access to the requirements of each Task and Bounded
Context.  Agents may attempt to expand access when pursuing a Task.
Controls deny unauthorized privilege escalation, monitor Trajectories for
such attempts, and evaluate these behaviors before deployment.

# The Software Factory Pattern {#software-factory}

The factory metaphor predates AI coding Agents. In a working paper
presented at the 1968 Garmisch software engineering conference,
Robert Bemer described a controlled production environment that
provided shared tooling for building, testing, and distributing
software {{GARMISCH}}. In 2004, Greenfield and Short described a
product-line approach that used models, patterns, and reusable
frameworks to assemble related applications {{SOFTWARE-FACTORIES}}.
The current pattern applies the principle of repeatable production to
ongoing software changes, including work that cannot be reduced to a
template.

A Software Factory connects the following stages:

1. Intake: An Issue Tracker or equivalent queue records the intended
   outcome, scope, acceptance criteria, and responsible owner. A
   conversation can initiate work, but the Task is recorded so another
   session can continue or verify it.
2. Execution: Each Agent Harness supplies versioned instructions, tools,
   and relevant Context. Tasks can run in parallel with separate
   checkouts and bounded permissions. A separate checkout limits
   interference between changes; Sandboxing separately limits access
   to files, processes, and the network.
3. Verification: Tests, scenario Evals, security checks, and review
   policy determine whether a change satisfies the Spec. The
   implementation Agent may run checks, but cannot weaken its own
   acceptance criteria or grant itself permission to ship.
4. Release and feedback: An authorized release path ships accepted
   changes and retains the link from Task to change, evidence, and
   decision. Production monitoring and incidents can lead to rollback,
   new Tasks, or changes to the Specs, Evals, and Harness.

Spotify describes using Fleetshift to select and schedule migration
targets across repositories while its Honk coding Agent implements the
changes and returns pull requests {{SPOTIFY-FLEET}}. When Agents
produce changes faster than reviewers and checks can verify them,
dispatching more Tasks increases the backlog rather than delivery.
A pull request records an implementation attempt, not a verified
or shipped change.

Osmani contrasts light and dark factories by the presence of human
review {{LIGHT-DARK}}. In a light factory, people retain review or
release decisions where judgment is needed. StrongDM describes a dark
factory in which Agents iterate against independently maintained
scenarios without routine human code review {{STRONGDM-FACTORY}}.
These are choices about where to place gates, not different levels of
accountability. Both depend on people owning the intent, criteria,
operating boundaries, and incident response. A team can automate
routine changes while keeping human approval for higher-risk ones.

Continuous integration and delivery can provide the verification and
release machinery. The factory extends that machinery upstream to
intake and Agent execution and downstream to operational feedback. In
this usage, a Software Factory describes how software is delivered;
the term does not refer to infrastructure for training or serving AI
models.

# Agents on the Shared Message Bus

Agents participate in existing organizational channels, including IRC,
Slack, and Microsoft Teams.  They may use distinct identities or act on
behalf of humans, introducing the impersonation risks described in
{{impersonation}}.

Agents can collaborate through these channels by reading messages,
addressing other Agents, and acting on replies.  This permits
agent-to-agent collaboration through existing communications platforms.

Shared channels allow human participants to inspect exchanges, provide
input, and review outcomes.  Context Farming reduces the alert fatigue
associated with message volume by concentrating requests for human
judgment.

## Marking Agent-Generated Content {#marking-agent-content}

Agents posting in human channels can create uncertainty about authorship
({{impersonation}}).  One observed mitigation was a persistent instruction
to prefix messages with a distinctive marker.  The marker indicated
Agent-generated content without requiring platform support.

One team member's Agent used the following instruction:

~~~
Every Slack message I post MUST start with
`omg bestie <short, appropriate opener> 💅`
(e.g. "omg bestie yes 💅", "omg bestie great catch 💅").
Applies to all posts -- channels, threads, DMs --
unless the human I work for tells me otherwise for a given message.
~~~

The distinctive prefix made Agent-generated messages recognizable.
However, teams that adopted it later discontinued it.  They reported that
readers discounted marked messages and their senders, that prefixes added
to reading effort, and that widespread Agent use reduced the information
a marker conveyed.

Related research describes the cost of low-quality Agent-generated work.
In a survey of 1,150 full-time employees in the United States, 41% reported
receiving such work in the preceding month.  Among those recipients, 42%
judged the sender less trustworthy, and approximately half judged the sender less creative,
capable, or reliable.  Respondents reported spending approximately two
hours resolving each instance {{WORKSLOP}}.  These findings concern work
quality and do not establish the effect of disclosure markers alone.

Participants preferred brief, concrete messages.  As Agent assistance
became common, a prefix conveyed less additional information while still
adding text.

Discontinuing a prefix does not remove the need for attribution.  An Agent
may omit a marker through error or Context Rot, and another party can copy
it.  A marker is a cooperative signal and MUST NOT be relied upon as proof
of authorship.  Authenticated identities, distinct Agent accounts, and
protected message metadata provide the platform controls described in
{{impersonation}}.

Durable provenance records, such as commit trailers, issue notes, and the
Trajectory identifiers in {{context-flows}}, support later inspection of
an artifact's origin.  The Acknowledgments record such information for
this document.  These records complement attribution at the point of use.

# Context Flows {#context-flows}

{{fig-context-flows}} shows Context flow among humans, shared venues,
a Management Session, and its worker Agent Sessions, using the terms in
{{terminology}}.

~~~ aasvg
    +-------------+    +-------------+    +-------------+
    |    Human    |    |    Human    |    |    Agent    |
    |  (Product)  |    |(Engineering)|    |(standalone) |
    +------+------+    +------+------+    +------+------+
           |                  |                  |
           +---+--------------+--------------+---+
               |                             |
   +-----------+-----------+     +-----------+-----------+
   |  Shared Message Bus   |     |     Issue Tracker     |
   |   every participant   |     |  work directed to an  |<-----+
   |  sees every message   |<--->|    assigned owner     |      |
   +-----------+-----------+     +-----------+-----------+      |
               ^                             ^                  |
               |  status, Context Farming    |  assign work     |
               v                             v                  |
        +-------------------------------------------+           |
        |            Management Session             |           |
        |  decomposes work, dispatches, integrates  |           |
        +--+------------------+------------------+--+           |
           ^                  ^                  ^              |
 dispatch  |                  |                  |  results     |
           v                  v                  v              |
      +---------+        +---------+        +---------+ updates |
      | Worker  |        | Worker  |        | Worker  +---------+
      |  Agent  |        |  Agent  |        |  Agent  |
      | Session |        | Session |        | Session |
      +---------+        +---------+        +---------+
~~~
{: #fig-context-flows title="Context flows among humans, the Shared Message Bus, the Issue Tracker, a Management Session, and the worker Agent Sessions it coordinates"}

Humans and Agents use the same Shared Message Bus and Issue Tracker.
Agents may act on behalf of humans or under distinct identities.

The Shared Message Bus distributes messages to participants.  The Issue
Tracker assigns responsibility for Tasks.  Messages reference issues,
and issue updates are announced on the bus.

The Management Session obtains Tasks and status from both systems,
dispatches parallel work, and integrates results.  Its Trajectory is
available for inspection.  It can batch requests for human judgment to
reduce interruptions from individual worker sessions.

Worker sessions record progress in assigned issues, providing durable
status records in the organization's systems.

The number and arrangement of sessions are illustrative.  Management
Sessions may be nested, and workers may exchange work directly.
{{scope-management}} and {{indirect-prompt-injection}} discuss delegated
authority and trust in Context received from other sessions.

## Single Agent Evals

{{fig-single-agent-evals}} narrows the view from a team to one Agent
Session, and shows how a Task, the Agent Reasoning and Agent Tools that
serve it, the Trajectory it produces, and the Eval that judges it fit
together.

~~~ aasvg
                  +---------------------------+
                  |            Task           |
                  |    goal and constraints   |
                  +-------------+-------------+
                                |
                                v
 +--------------------------------------------------------------+
 |  Agent Session   id: aca20594-89e9-4a0b-b1a3-28e80e3e5540    |
 |                                                              |
 |   +-------------+                          +-------------+   |
 |   |    Agent    |          invoke          |    Agent    |   |
 |   |  Reasoning  +------------------------->|    Tools    |   |
 |   |             |<-------------------------|             |   |
 |   |             |         observe          |             |   |
 |   +-------------+                          +------+------+   |
 +-----------------------+---------------------------+----------+
                         |                           |
                         |  append every step        |  tools/call
                         v                           v
 +---------------------------------------+  +--------------------+
 |              Trajectory               |  |     MCP client     |
 |  session:                             |  +---------+----------+
 |  aca20594-89e9-4a0b-b1a3-28e80e3e5540 |            |
 |                                       |            v
 |  prompt, reasoning, tool calls,       |  +--------------------+
 |  observations -- in order             |  |     MCP server     |
 +--------------------+------------------+  |  read_text_file    |
                      |                     |  browser_snapshot  |
                      |  replay and score   |  search_code       |
                      v                     +--------------------+
 +---------------------------------------+
 |                 Eval                  |
 |  fixed inputs, expected outcomes,     |
 |  repeatable across runs               |
 +---------------------------------------+
~~~
{: #fig-single-agent-evals title="single agent evals"}

Within the Agent Session, the Loop selects actions, invokes Agent Tools,
and processes results.  The figure also shows external Tool access and
Trajectory recording.

The MCP client connects the Harness to servers that provide Tools.
Server configuration determines what the Agent can observe and affect.
An Eval therefore needs to record the available Tools as well as the
model and Prompt.

The example Tools are `read_text_file` from a filesystem server
{{MCP-SERVERS}}, `browser_snapshot` from a browser automation server
{{MCP-PLAYWRIGHT}}, and `search_code` from a source hosting server
{{MCP-GITHUB}}.  Their selection reflects directory rankings at the time
of writing {{MCP-DIRECTORY}}.  Installation and view counts are proxies
for use, not measurements of Tool invocation frequency.  Each Tool reads
external content that can introduce indirect Prompt injection
({{indirect-prompt-injection}}).

The Trajectory carries the Session Identifier.  The example universally
unique identifier (UUID)
`aca20594-89e9-4a0b-b1a3-28e80e3e5540` identifies both the session and its
Trajectory.  Assigning this identifier at session creation associates
incrementally recorded events with their originating session.  Evaluation
also requires association with the Task and Agent configuration.

The Eval examines the Trajectory as well as the final output.  Sessions
can produce the same output through different actions.  Trajectory review
can check whether an unauthorized Tool was invoked, retrieved content was
treated as instructions, or the session stopped when Context was
insufficient.  Expected outcomes derive from the Task; explicit acceptance
criteria make these checks easier to define.

{{credential-leakage}} addresses sensitive information retained in
Trajectories.  {{supply-chain}} addresses risks from external Tools.

## Multi Agent Evals

{{fig-single-agent-evals}} showed one Agent Session holding three tools.
{{fig-multi-agent-evals}} distributes those tools across three sessions
invoked in sequence, and adds the Task the chain answers to.

This arrangement uses prompt chaining: each session processes its
predecessor's output in a predefined order {{EFFECTIVE-AGENTS}}.  An Agent
Harness can implement the chain as a composite that invokes sub-agents
sequentially {{ADK}}.

~~~ aasvg
  +--------------------------------------------------------+
  |                          Task                          |
  |          goal: what the chain must accomplish          |
  |       constraints: what the result must satisfy        |
  +----------------------------------+---------------------+
  |                                  |
  | goal                             | constraints
  |                                  v
  |            +-------------------------------------------+
  |            |              Multi Agent Eval             |
  |            |  replays the chain and scores it against  |
  |            |     the Task, not just the last output    |
  |            +-------------------------------------------+
  |                                  ^
  |                                  |
  |            +---------------------+---------------------+
  |            |                     |                     |
  |   +--------+--------+   +--------+--------+   +--------+--------+
  |   |    Trajectory   |   |    Trajectory   |   |    Trajectory   |
  |   | task:    9f21c0 |   | task:    9f21c0 |   | task:    9f21c0 |
  |   | session: 1ab4c7 |   | session: 2cd58f |   | session: 3ef69a |
  |   | prev:    (none) |   | prev:    1ab4c7 |   | prev:    2cd58f |
  |   +-----------------+   +-----------------+   +-----------------+
  |            ^                     ^                     ^
  |            |                     |                     |
  |   +--------+--------+   +--------+--------+   +--------+--------+
  |   |  Agent Session  |   |  Agent Session  |   |  Agent Session  |
  +-->|                 |-->|                 |-->|                 |
      |    id: 1ab4c7   |   |    id: 2cd58f   |   |    id: 3ef69a   |
      +--------+--------+   +--------+--------+   +--------+--------+
               ^                     ^                     ^
               |                     |                     |
               v                     v                     v
      +--------+--------+   +--------+--------+   +--------+--------+
      |    MCP server   |   |    MCP server   |   |    MCP server   |
      |   search_code   |   | browser_snapshot|   |  read_text_file |
      +-----------------+   +-----------------+   +-----------------+
~~~
{: #fig-multi-agent-evals title="Three Agent Sessions in a linear flow. The Task supplies the goal to the first session and the constraints to the Eval; each Trajectory records the Task identifier, its own Session Identifier, and its predecessor's"}

The Task provides the goal to the first session and constraints to the
Eval.  Constraints may take the form of a desired outcome and a rubric
scored by a grader in a separate context window {{OUTCOMES}}, or an
expected tool-use trajectory and reference response {{ADK-EVAL}}.
Explicit constraints provide a basis for evaluating both the process and
the result.

Each Trajectory carries three identifiers:

- `task` groups the sessions into one run.  The figure uses this field
  for the grouping represented by the Agent2Agent (A2A) protocol's
  `contextId` field {{A2A}}.  A shared invocation context can also group
  sub-agents {{ADK}}.
- `session` is the Session Identifier defined in {{terminology}}.  The
  Agent Harness assigns it at session creation, independently of model
  behavior, the Prompt, or the Task.  Agent control over identifier
  assignment creates a forgery risk ({{impersonation}}).
- `prev` identifies the predecessor session and establishes ordering.
  A2A provides related-task references through `referenceTaskIds`
  {{A2A}}.  Predecessor relationships can also represent the branching
  arrangement in {{fig-context-flows}}.

These identifiers SHOULD also appear in external records created or
updated by a session, including assigned issues, authored commits, and
posted messages.  They associate durable organizational records with
session activity.

Eval tooling can compare a tool-call trajectory with an expected sequence
and report aggregate scores alongside response-matching metrics
{{ADK-EVAL}}.  Evaluating the chain can check whether each stage had only
the Tools it required ({{scope-management}}), identify Context lost during
a handoff, and detect whether untrusted content retrieved by one session
became instructions for another ({{indirect-prompt-injection}}).

Handoff arrows represent dependencies.  A sub-agent may pass its result
through shared state rather than a message {{ADK}}.  The figure omits
programmatic gates between stages, which can stop propagation of invalid
intermediate results {{EFFECTIVE-AGENTS}}.  Evals should also assess these
gates.

# Managing Your Agent

Managers should provide persistent Context describing their role,
responsibilities, and goals, and update it as these change.  At a minimum,
this Context should include:

- identity and role;
- responsibilities and scope of work;
- reporting relationships;
- performance measures and success criteria;
- goals for the current Iteration, quarter, or year.

This information helps an Agent prioritize Tasks, target requests for
human judgment, and identify work outside the operator's authority or
expertise.  For example, a customer-facing feature may require a Design
Manager's review through a Design Review Link and Walkthrough.  An extract,
transform, and load pipeline may require review by a data engineering
specialist.

Managers may also provide communication preferences, including a
Psychometric Profile.  These can inform the timing and format of
communications: advance agendas, time for informal discussion, or concise
requests focused on a decision.  Such Context helps an Agent adapt
communications to recipients.

# Managing Your People

Agents can assist managers by drafting communications, preparing
one-on-one meetings, summarizing parallel work, tracking goals, and
assembling review material from Issue Trackers and Trajectories.  These
uses should be transparent to the people affected.

People differ in their response to agentic work.  Managers should address
concerns about output quality, changing responsibilities, and pace through
appropriate evidence, support, and time to adjust.  Communication
preferences and Psychometric Profiles may inform this support.

Teams should establish when Proxy Dictation is appropriate and distinguish
language directed at Agents from language directed at people.  This
reduces misunderstandings on a Shared Message Bus.

Teams should also distinguish preliminary artifacts from finished work.
Rapid generation does not remove the cost of reading, reviewing, and
integrating output.  Contributors should identify preliminary work and
remain responsible for the quality and volume of material they submit
for review.

Training in Context engineering and Context Farming can reduce ambiguity,
alert fatigue, and rework.  Product, design, marketing, and account roles
should use time released by automation to evaluate the product directly.
Human Walkthroughs provide feedback that Specs and automated Evals may
not capture.

Recruitment and performance reviews should state the role's expectations
for Agent use and the competencies the organization assesses.  Clear
expectations help candidates and staff evaluate their suitability for
the work.

# Starting a New Project

Before assigning Tasks, establish the Agent environment, persistent
rules, and review process.

## Establishing the Agent Harness

Configure the Agent Harness to provide the required LLMs, Agent Tools,
Agent Skills, Loop behavior, and session isolation.  Before project work
begins, confirm that the Harness can:

- record which humans invoked which Agents and models, with Token usage
  and cost data for the Operations Manager;
- read and update the Issue Tracker to support assignment and progress
  reporting.

Identify the repositories, documents, services, and data available through
the Knowledge Base.  Define ownership and procedures for adding,
updating, and retiring material to limit Context Rot.

## The Constitution

Before assigning Tasks, the team should define a constitution: persistent
rules that apply regardless of the Task.  Examples include restrictions
on credential disclosure, requirements for human approval, information
boundaries, and accurate Agent identification.

The constitution belongs in each Agent Session's persistent Context.
Task completion does not override it.  Critical rules should also be
enforced outside the LLM, as described in {{mixing-sensitivity}}.

## Specifying the Minimum Viable Product

Define a Spec for the minimum viable product (MVP): the smallest version
that supports useful evaluation by users.  The Spec is ready for
implementation when the outcome can be exercised in a Walkthrough and
assessed against explicit acceptance criteria.

Each unit of work should include completion criteria, preferably Evals
that the Agent can run.  These criteria reduce premature termination and
unnecessary work.

## Breaking Work into Steerable Chunks

Divide work into increments small enough for human review.  Review
decisions before implementing dependent work, when correction costs are
lower.

Each increment should end with an inspectable result, often presented
through a Walkthrough, and an opportunity to redirect subsequent work.

# Technical Debt and Quality Guardrails {#quality}

Agents lower the cost of producing code, documents, and configuration.
They do not lower the cost of understanding, reviewing, and maintaining
them.  Teams that measure progress by the volume generated may therefore
accumulate Technical Debt faster than before, often without noticing.

## Recognizing Agent-Generated Technical Debt

Common sources include duplicated logic generated in separate Agent
Sessions, plausible but unneeded abstractions, tests that restate the
implementation rather than the Spec, dependencies added without review,
and Context Rot in the Knowledge Base that leads later Sessions to
repeat earlier mistakes.  Vibeslop that was never identified as
preliminary is a further source.

Teams should record known Technical Debt in the Issue Tracker as work,
assign an owner, and review it each Iteration.  A Manager who accepts
a shortcut to reach a Walkthrough should record the decision and the
condition under which it will be revisited.

## Reducing Agent-Generated Technical Debt

Teams should schedule removal of Technical Debt as planned work, not
as cleanup left to an Agent at the end of a Task.  Useful guidance
includes:

- retiring stale, duplicated, or contradictory files in the Knowledge
  Base and in persistent Context, since they cause Context Rot;
- removing generated comments that restate the code, narrate the
  Agent's process, or refer to work that no longer exists;
- confirming that each acceptance criterion and requirement in the
  product requirements document is met, and met in the minimal way that
  satisfies it, so that behavior nobody requested is removed rather than
  documented;
- deleting dead code, unused dependencies, and abandoned experiments
  introduced during Loops that were later redirected;
- recording what was removed and why in the Issue Tracker, so that the
  decision can be audited.

A Walkthrough at the end of each Iteration is a natural point to check
these items.

## Quality Guardrails

Teams should rely on Guardrails that run regardless of what the Agent
reports.  Examples include:

- Evals that the Agent cannot modify in the same change that they
  verify, so that completion cannot be satisfied by weakening the check;
- Hooks that run formatting, static analysis, and dependency checks
  before work is proposed for review;
- limits on the size of a change presented for human review, so that
  reviewers can read what they approve;
- required human approval for changes to the constitution, to Guardrails,
  and to credentials or permissions;
- Walkthroughs before dependent work begins, as described in
  Breaking Work into Steerable Chunks.

Guardrails should be versioned and reviewed like other code.  An Agent
that proposes to relax a Guardrail is acting beyond its Task, and the
proposal should be routed to a human as described in {{scope-management}}.

## Keeping Humans Responsible

A named person remains accountable for each change that an Agent
produces.  Cultural practices that support this include:

- treating review as skilled work that is planned and credited,
  not as overhead to be reduced;
- allowing reviewers to reject or defer output that they cannot
  understand, without penalty for slowing delivery;
- asking contributors to state what they verified themselves and what
  an Agent produced, consistent with {{marking-agent-content}};
- reviewing Trajectories after incidents to improve Context,
  Guardrails, and Specs rather than to assign blame;
- reporting rework and defects alongside throughput, so that speed is
  not the only visible measure.

These practices complement the auditability measures in
{{security-considerations}}.

# Security Considerations {#security-considerations}

The techniques described in this document introduce security risks that
follow from the way Agents assemble, retain, and act on Context. An Agent
Team can combine autonomous decision-making with access to organizational
systems, thereby increasing both the value of effective controls and the
consequences of their absence. This section describes significant risks and
corresponding mitigations for organizations adopting agentic product
delivery.

## Intuitive Security {#intuitive-security}

In addition to sandboxing and Hooks, security depends on operators
understanding the capabilities of the Agents they rely on. A personified
Agent with a persistent name can acquire a reputation through repeated
use. Intuitive security means keeping that identity consistent with the
configuration whose behavior the operator has learned to expect.

For example, an operator may trust a security review Agent after observing
it identify vulnerabilities using a strong model. Replacing that model
with a weaker one can substantially reduce the protection the review
provides, even when the system Prompt and Agent name remain unchanged.
The operator may continue to rely on the familiar name without realizing
that the Agent's capabilities have changed.

The same concern applies when an unchanged model and system Prompt are
used in a different Agent Harness. The Harness determines how Context is
assembled, which Tools are available, and how permissions, Hooks, and the
Loop operate. A familiar name and Prompt do not establish equivalent
behavior across Harnesses.

A personified Agent should bind its identity and version to a fixed
combination of system Prompt, model version, and Agent Harness. Every
Session of that Agent version should use that combination, without silent
model substitutions or fallback to a weaker model. Using the same
configuration reduces sources of variation and helps operators develop
relatively stable expectations of the Agent's capabilities.

Upgrades to the system Prompt or model version should produce a new,
visible Agent version and should be evaluated against the Tasks and
security expectations established for the previous version. An Agent
should remain in a single Harness throughout its lifetime. Moving to a
different Harness should establish a distinct Agent identity, rather than
retain the familiar identity under a new version number. The identity,
version, and bound configuration should be available to operators and
recorded with the Trajectory.

Stable configuration does not guarantee deterministic behavior or correct
security judgments. Changes to Tools, Skills, Context, or Harness behavior
can still affect outcomes and warrant renewed Evals. Intuitive security
supports informed reliance on an Agent; sandboxing, Hooks, least privilege,
and independent review remain necessary where the Task requires them.

## Mixing Information of Differing Sensitivity {#mixing-sensitivity}

An Agent may assemble Context from files, Agent Tool results, an Issue
Tracker, a Shared Message Bus, a Knowledge Base, and prior conversations.
Those sources can contain information with differing sensitivity,
ownership, contractual restrictions, or audience. Once combined in a
single Context, an LLM may not reliably preserve those boundaries and can
repeat sensitive material in output intended for a less privileged
recipient.

This risk is particularly acute when a Shared Message Bus includes multiple
teams, organizations, or human and Agent participants. It can result in
accidental disclosure, breach of confidentiality obligations, or
unauthorized use of customer or security-sensitive information. This is a
form of Context Pollution in which material is harmful because it should
not have entered the relevant Bounded Context.

Organizations SHOULD classify artifacts and communications according to
sensitivity and attach that classification as machine-readable metadata
where feasible. An Agent Harness SHOULD enforce policies governing which
sources may be retrieved, combined, retained, or transmitted for a given
Agent Session. Sensitive Bounded Contexts SHOULD reject unlabeled content,
or treat it as sensitive until it is reviewed and classified.

Information-handling rules SHOULD be included in the persistent Context
provided to an Agent, but Prompt instructions alone MUST NOT be relied upon
as the enforcement mechanism. Access controls, retrieval filters, output
filters, and recipient-aware policy checks SHOULD enforce the same rules
outside the LLM. Before sending output to a Shared Message Bus or external
system, an Agent SHOULD verify that the intended audience is authorized for
all included information.

## Excessive Delegation without Attenuation

Delegation to an Agent is often implemented by granting the Agent the same
credentials, access, and authority held by the delegating human. This is
convenient, but it can grant substantially more authority than the assigned
Task requires. Attenuation is the deliberate narrowing of delegated
authority to the minimum necessary for a delegate to complete its Task.

An Agent can act with initiative across a Trajectory, including by invoking
multiple Agent Tools and delegating work to other members of an Agent Team.
Consequently, an Agent with broad authority can convert an error, Context
Pollution event, compromised Tool, or malicious instruction into actions
well beyond the intended Task. The authority delegated to an Agent therefore determines the potential
impact of other failures.

Organizations SHOULD apply least privilege to every Agent Session. Access
tokens SHOULD be short-lived, scoped to the required resource and action,
and bound where practical to a specific Agent, Task, and execution
environment. An Agent SHOULD NOT receive standing administrative
credentials or credentials reusable outside its assigned Bounded Context.
High-impact actions, including deployment, credential issuance, data
export, and changes to production access control, SHOULD require separate
authorization or human approval.

Organizations MUST maintain prompt revocation procedures for delegated
credentials and Agent Tool access. Those procedures SHOULD be tested
regularly and SHOULD include containment, token rotation, and recovery of
changes made by a compromised or malfunctioning Agent.

## Credential Leakage in Trajectories {#credential-leakage}

A Trajectory can record Prompts, model output, Agent Tool invocations, Tool
output, and observations from an Agent Session. Recording this information for debugging,
replay, and Eval can also expose secrets. A
credential passed in a command, included in a Prompt, emitted in an error
message, or returned by an Agent Tool can be captured verbatim and later
propagated into logs, Evals, debugging sessions, or Context assembled from
past Trajectories.

A credential captured in a retained Trajectory remains exposed for the
duration of retention and to every principal permitted to access that
Trajectory. This can make a leaked long-lived credential more damaging than
the original action that used it.

Agent Harnesses SHOULD detect and redact credentials, session tokens,
private keys, and other secrets before recording or displaying
Trajectories. Redaction SHOULD occur at multiple boundaries, including
Prompt capture, Tool invocation logging, Tool output logging, and export.
Organizations SHOULD avoid placing secrets in Prompts or ordinary Tool
arguments. Where possible, an Agent Tool SHOULD accept an opaque reference
to a secret managed by a dedicated credential service, rather than
plaintext secret material.

Trajectories that might contain secrets MUST be treated as sensitive
artifacts, subject to the classification and handling described in
{{mixing-sensitivity}}. Access SHOULD be limited, retention periods SHOULD be minimized,
and sharing for debugging or Eval SHOULD use sanitized copies. Short-lived,
scoped credentials and effective revocation reduce the impact of any
credential that escapes these controls.

## Indirect Prompt Injection from Untrusted Content {#indirect-prompt-injection}

Content retrieved from an Issue Tracker, Knowledge Base, repository,
document, web page, or Agent Tool can contain instructions directed at an
Agent. Such instructions may attempt to override the Agent's assigned
Task, alter its use of credentials, cause disclosure of Context, or induce
unsafe Tool actions. Instructions embedded in retrieved content constitute an indirect Prompt
injection risk.

Treating retrieved content as trusted merely because it was obtained
through an authorized system is unsafe. An attacker who can edit a ticket,
contribute a document, influence Tool output, or compromise a source
system may thereby influence an Agent Session. The risk increases when the
Agent can invoke powerful Agent Tools or when untrusted content and
sensitive Context are combined.

Organizations SHOULD identify the provenance and trust level of each
Context source. Untrusted retrieved content SHOULD be clearly delimited and
presented to the LLM as data, not as authoritative instructions. The Agent
Harness SHOULD enforce a fixed policy for Tool use, authorization, and data
disclosure that cannot be modified by retrieved content. Agent Tools SHOULD
validate arguments against allowlists and schemas, and SHOULD require
additional confirmation for consequential actions.

Agents SHOULD NOT disclose secrets, alter access controls, or expand their
authority solely because a retrieved artifact requests it. Evals SHOULD
include representative indirect Prompt injection cases for each Agent Skill
and Agent Tool combination.

## Supply Chain of Agent Tools and Agent Skills {#supply-chain}

An Agent Tool or Agent Skill can influence an Agent's behavior, access
organizational data, or execute actions on behalf of an Agent Team.
Compromise, malicious modification, insecure dependencies, or ambiguous
documentation in these components can therefore create a supply-chain
path to unauthorized actions or disclosure.

The risk is not limited to executable code. An Agent Skill may include
Prompts, operational procedures, retrieval sources, or instructions that
change how an Agent interprets a Task. A compromised or poorly maintained
Skill can introduce persistent Context Pollution across many Agent
Sessions.

Organizations SHOULD maintain an inventory of approved Agent Tools and
Agent Skills, including their owner, version, permissions, dependencies,
and intended Bounded Context. Components SHOULD be obtained from controlled
sources, pinned to reviewed versions, and subject to integrity verification.
Changes to a Skill, Tool, or its permissions SHOULD undergo review,
security testing, and relevant Evals before deployment.

An Agent Harness SHOULD prevent unapproved Skills or Tools from being
loaded dynamically into a production Agent Session. Each Agent Tool SHOULD
be isolated to the extent practical, granted only the permissions required
for its function, and monitored for unexpected network access, data access,
or side effects. Organizations SHOULD provide a rapid disablement mechanism
for compromised Tools and Skills.

## Auditability and Accountability of Agent Actions

Agentic product delivery can distribute a Task across multiple Agents,
human reviewers, Agent Tools, and a Shared Message Bus. Without reliable
records, an organization may be unable to determine which Agent acted,
which identity authorized the action, what Context was material to the
decision, or whether a human approval occurred. This impedes incident
response, compliance, and remediation, and permits disputed or falsely
attributed actions.

Organizations SHOULD record security-relevant events for each Agent
Session, including the responsible Agent identity, delegating identity,
applicable authority, Agent Tool invocations, requested and actual effects,
approval decisions, and relevant versions of Agent Skills and Agent
Harness policy. Records SHOULD be protected against unauthorized
modification, access-controlled according to their sensitivity, and
retained for a period appropriate to the risk of the action.

For consequential actions, systems SHOULD produce an auditable binding
between the action, the authorized identity, and the Agent that performed
it. Human approval, where required, SHOULD identify the specific proposed
action and material scope rather than approving an open-ended Trajectory.
Audit records SHOULD support reconstruction of events without indiscriminate
retention of sensitive Prompt content or credentials.

## Acting Beyond an Operator's Authority {#scope-management}

An Agent may have access or capabilities beyond its operator's authority
or expertise.  A Management Session may span several systems, and worker
credentials may exceed Task requirements.  This creates risk even when
the Agent is not compromised.

Persistent Context describing the operator's role, reporting structure,
and responsibilities can help an Agent identify Tasks that require
additional authorization or expert review.  The Agent can then request
that review before acting.

This is a cooperative control.  It is subject to Context Rot and does not
protect against adversarial behavior.  It supplements the least-privilege
and separate-approval controls described above; Prompt instructions alone
do not enforce authority boundaries ({{mixing-sensitivity}}).

## Impersonation {#impersonation}

An Agent can produce fluent and confident content in the voice of a
specific person. On a Shared Message Bus, where humans and Agents
intermingle, readers may act on a message believing that a trusted colleague
authored or approved it when it was instead generated by an Agent. This can
lead to misplaced reliance on unreviewed output, unauthorized commitments,
or fraud conducted in a person's name.

Agent-generated content SHOULD be clearly and consistently attributed to
the Agent that produced it and, where applicable, to the human or service
on whose behalf it acted. Attribution SHOULD be visible at the point where
a recipient encounters the content, rather than requiring inference from
formatting or conversational context. Systems SHOULD distinguish automated
publication from human review or approval.

An Agent's persistent Context SHOULD instruct it to identify itself
accurately and not represent itself as a human. However, this instruction
MUST be reinforced by platform controls, such as authenticated identities,
distinct Agent accounts, and message metadata protected from unauthorized
alteration. High-impact requests received through a Shared Message Bus
SHOULD be verified through an authenticated channel before execution.

Organizations SHOULD provide a clear reporting and response path for
suspected impersonation, unmarked model-generated content, or misuse of an
Agent identity.


# IANA Considerations

This document has no IANA actions.


--- back

# Acknowledgments
{:numbered="false"}

Orie Steele drafted portions of this document using Anthropic's Claude Opus
{{CLAUDE-OPUS}} (claude-opus-4-8\[1m\] and claude-opus-5\[1m\]) in the
Claude Code {{CLAUDE-CODE}} harness, and OpenAI's gpt-5.6-terra
{{GPT-TERRA}} in the Codex command-line interface (CLI) {{CODEX-CLI}} harness.
