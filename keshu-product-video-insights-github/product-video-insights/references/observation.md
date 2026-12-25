# Observation framework

All scenarios, sample utterances and command paths in this framework are hypothetical.

The analysis should identify:

- What users are trying to accomplish
- What users actually do
- What additional effort users must invest
- Where users experience uncertainty or difficulty
- How users adapt to product limitations
- What users avoid doing
- How users create their own solutions
- What triggers positive or negative emotional responses
- What unexpected value users discover in the product
- What opportunities exist to improve or reinvent the product

## Video Analysis Method

Analyze the available video systematically and in chronological order.

Use multiple observation passes whenever technically possible.

### Pass 1 — Understand the Context

Establish:

- Product category, brand, and model
- Core product functions
- Intended users
- Intended use cases
- Actual usage environment
- User goals
- Objects and accessories involved
- The user's apparent familiarity with the product
- The overall sequence of product interaction

Distinguish between natural product usage, professional demonstrations, scripted reviews, sponsored content, unboxing videos, and controlled product tests.

Identify the limitations each video format may introduce.

### Pass 2 — Observe Physical Behavior

Examine the user's interaction with the product in detail.

Pay particular attention to:

- Hand movements
- Finger placement
- Grip changes
- Body posture
- Head and eye movements
- Physical effort
- Pauses
- Repeated actions
- Changes in operating sequence
- Interaction with surrounding objects
- Improvised tools
- Preparation activities
- Cleaning and maintenance
- Product storage
- Recovery from errors
- Facial expressions
- Small reactions immediately before and after an action

Use detailed frame inspection around potentially meaningful moments whenever available.

Examine what happens before, during, and after each significant interaction.

Do not limit the analysis to the product's primary operating process.

### Pass 3 — Analyze Speech and Opinions

Examine the user's spoken comments, spontaneous reactions, explanations, complaints, expectations, comparisons, and recommendations.

Pay particular attention to statements such as:

- "I always have to..."
- "I wish it could..."
- "The annoying thing is..."
- "I'm not sure if..."
- "It would be easier if..."
- "I usually don't use this."
- "What I normally do is..."
- "You have to be careful when..."
- "I finally figured out how to..."
- "I didn't expect this."
- "This is actually really useful."

Preserve important original quotations and provide translations when appropriate.

Distinguish direct user statements from the researcher's interpretation.

### Pass 4 — Compare What Users Say and Do

Compare verbal statements with observable behavior.

Look for:

- Behaviors that confirm spoken opinions
- Behaviors that contradict spoken opinions
- Difficulties that users never mention
- Problems users have normalized
- Positive experiences users struggle to articulate
- Differences between intended and actual usage

Give particular attention to discrepancies between what users say and what they do.

For example, a reviewer may describe a coffee machine as easy to clean while spending considerable time disassembling components, rinsing parts, wiping surfaces, and reassembling the machine.

Such discrepancies may reveal hidden product design opportunities.

## Field notes for the four passes

- **Context.** Label intent from a manual, specification or speaker, with a locator. Mark guessed goals and familiarity as tentative. Record the surface, light, space, noise, wet hands, other people and occupied hands only where supported. Treat stated experience as self-report. An edited review can hide failed attempts, a scripted demo selects steps, sponsorship can shape emphasis, unboxing favors first use, and a controlled test changes the task. Even natural footage is a selected sample. Mark unknown sponsorship as unknown.
- **Movement.** Write the sequence as starting state → action → product response → next action. Check approach, setup, use, recovery, teardown, maintenance and storage. Inspect an uninterrupted window before and after salient moments. A grip shift is visible. Force, pain and the reason for the shift require additional evidence. Count attempts only when boundaries are visible. Do not time through cuts, speed changes or replays.
- **Speech.** Attribute each line to its speaker. Distinguish live speech, dubbed narration, translated captions, creator claims and bystander comments. Verify transcripts against audio if possible. Keep meaningful original words beside a labeled translation. Identify uncertain recognition or paraphrase without quotation marks. Log device sounds separately.
- **Comparison.** Pair speech with the same task, actor and product state. Label agreement, tension, unmentioned behavior, report only or incomparable. A narrated opinion may refer to a different phase or comparison baseline. Preserve both accounts. Ask a neutral question such as “What were you checking there?” before settling on a cause.

## Optional local frame inspection

Use native playback and listening when available. For an accessible standalone local video, run these commands from the skill folder, replacing the example paths and times. Requires Python 3.9+ and FFprobe on PATH, plus FFmpeg 5.1+ to extract frames. The research workflow also works without these utilities.

```sh
python3 scripts/inspect_video.py "/path/to/clip.mp4"
python3 scripts/inspect_video.py "/path/to/clip.mp4" --start 00:00:08 --end 00:00:12 --step 0.25 --out "/path/to/review/V01-detail"
```

The first command reports media metadata including audio stream presence. The second writes JPEGs and a manifest into a new directory for the requested interval, end excluded. Use a fresh folder per interval. Compare the saved frame times with playback before citing. The step is a minimum spacing in seconds, so actual sample times may differ. Inspect nearby frames more densely for brief gestures. Only cite what was inspected. A stream can be silent or out of sync.

## Coding distinctions

| Decision | What to check |
|---|---|
| Workaround or Repurposing | Does the goal stay the same while the route changes, or is the goal new relative to documented intent? If intent is unknown, leave the distinction open. |
| Hesitation or waiting | Check whether the machine is still running, narration interrupts, or a decision is visibly being reconsidered. A pause alone is ambiguous. |
| Repetition or Troubleshooting | A retry and a diagnostic sequence can share one event ID. Exclude required cycles, repeated passes over different areas and editorial replays. |
| Overhead or Compensation | Separate added work from how the body adjusts. An ordinary cleaning step can count as work without constituting a usability failure. |
| Avoidance or omission | Look for a stated reason or a clear decision to abandon or substitute in context. A feature outside the filmed task tells us little. |
| Affect or ambiguous motion | Describe the signal and preceding interaction. Check whether a joke, prompt, cut or unrelated event intervened. Preserve pleasant surprises too. |

## The Nine Behavioral Observation Dimensions

All examples below are hypothetical illustrations. Never reuse them as study evidence.

### 5.1 Workaround — 替代行为

Definition

A behavior in which users adopt alternative tools, methods, or operating procedures to overcome product limitations and achieve their original goals.

Observe whether users:

- Introduce additional tools or accessories
- Modify the intended operating procedure
- Create improvised solutions
- Combine the product with unrelated objects
- Bypass existing product limitations

Research question

What problems are users solving for themselves that the product could potentially solve for them?

Design inspiration

Transform effective user-created solutions into native product capabilities.

Example

A coffee machine cannot accommodate a tall travel mug, so the user prepares coffee in a smaller cup and then transfers it into the travel mug.

### 5.2 Hesitation — 犹豫行为

Definition

A behavior in which users pause, delay, repeatedly inspect, or tentatively interact with a product because of uncertainty about its operation, meaning, status, or expected outcome.

Observe whether users:

- Pause before pressing a button
- Move between multiple controls
- Repeatedly inspect symbols or labels
- Consult instructions during operation
- Seek confirmation before proceeding
- Express uncertainty about what will happen next

Research question

Where does the product create unnecessary cognitive effort or decision-making uncertainty?

Design inspiration

Make product functions, operating procedures, system status, and expected outcomes easier to understand.

Example

A user moves their finger between the single-shot and double-shot buttons before consulting the instruction manual.

### 5.3 Overhead — 隐形工作

Definition

The additional preparation, assistance, monitoring, maintenance, cleaning, management, or recovery work required to obtain and sustain the product's core benefits.

Observe whether users:

- Perform extensive preparation
- Assemble or disassemble components
- Manage multiple accessories
- Clean the surrounding environment
- Perform frequent maintenance
- Monitor the product unnecessarily
- Carry out additional tasks before or after normal usage

Research question

What additional work must users perform to enjoy the product's core value?

Design inspiration

Eliminate, simplify, automate, or integrate unnecessary supporting tasks.

Example

After preparing a latte, the user must empty the grounds, rinse the portafilter, clean the steam wand, empty the drip tray, and wipe the countertop.

### 5.4 Repetition — 重复行为

Definition

A behavior in which users repeat the same or similar actions to achieve an intended result, confirm product responsiveness, or compensate for inconsistent performance.

Observe whether users:

- Press the same button multiple times
- Repeat an operating procedure
- Reposition the product repeatedly
- Make frequent adjustments
- Repeat an action to obtain satisfactory results
- Check the same product status multiple times

Distinguish meaningful repetition from actions that are naturally required by the task.

Research question

Why does the user need to perform the same action more than once?

Design inspiration

Improve first-attempt success, responsiveness, feedback, accuracy, and operational efficiency.

Example

A user presses the extraction button several times because the coffee machine provides no immediately visible response.

### 5.5 Troubleshooting — 故障修复

Definition

A sequence of actions performed by users to identify, diagnose, resolve, or recover from unexpected product behavior, operational errors, or performance failures.

Observe whether users:

- Restart the product
- Remove and reinstall components
- Inspect connections
- Test different settings
- Search for the cause of a problem
- Consult instructions or external information
- Manually restore normal operation

Research question

How much diagnostic and recovery work does the product transfer to the user?

Design inspiration

Improve reliability, error prevention, fault detection, self-diagnosis, recoverability, and actionable guidance.

Example

The coffee machine makes an operating sound without dispensing water. The user checks the water level, reinstalls the water tank, and restarts the machine.

### 5.6 Repurposing — 意外使用

Definition

A behavior in which users employ the product's functions, physical characteristics, or structural features to accomplish goals beyond its originally intended use.

Observe whether users:

- Apply the product to unexpected tasks
- Discover secondary functions
- Use components independently
- Introduce the product into new environments
- Combine product functions in unconventional ways
- Create entirely new usage scenarios

Research question

What additional value are users discovering that the original product design may have overlooked?

Design inspiration

Explore new functions, usage scenarios, customer segments, product concepts, and adjacent product categories.

Example

A user places a croissant on the coffee machine's cup-warming surface to keep breakfast warm.

### 5.7 Compensation — 身体补偿

Definition

A behavior in which users adjust their posture, grip, movement, physical effort, or body position to accommodate the product's physical characteristics or ergonomic limitations.

Observe whether users:

- Bend, twist, or stretch their bodies
- Change their grip frequently
- Use both hands for an apparently simple operation
- Apply considerable physical force
- Support one arm with another
- Reposition their bodies to improve visibility
- Stabilize the product manually

Research question

How is the user's body adapting to the product, and how could the product better accommodate natural human movement?

Design inspiration

Improve ergonomics, accessibility, physical comfort, weight distribution, visibility, stability, and mechanical design.

Example

A user holds down the coffee machine with one hand while leaning forward and applying considerable force to lock the portafilter with the other hand.

### 5.8 Avoidance — 回避行为

Definition

A behavior in which users deliberately or habitually reduce, skip, abandon, or avoid a product function, operating procedure, or usage scenario because of perceived effort, inconvenience, uncertainty, risk, or previous negative experiences.

Observe whether users:

- Skip available functions
- Avoid particular settings
- Abandon tasks before completion
- Prefer simpler alternatives
- Stop using certain accessories
- Explicitly describe functions they rarely use
- Restrict product usage to a narrow range of scenarios

Do not interpret the simple absence of a behavior as evidence of avoidance.

Research question

What prevents users from accessing the value of an existing product capability?

Design inspiration

Reduce the practical, physical, cognitive, and emotional costs associated with using a function.

Example

A user explains that they stopped making lattes because cleaning the steam wand requires too much effort.

### 5.9 Affect — 情绪外露

Definition

Observable positive or negative emotional responses expressed through facial expressions, vocal reactions, language, gestures, or body movements during product interaction.

Observe whether users:

- Sigh
- Frown
- Laugh
- Smile
- Express surprise
- Show frustration
- Express satisfaction
- Demonstrate relief
- Display excitement
- React spontaneously to unexpected outcomes

Identify the specific product interaction immediately preceding each emotional response.

Avoid making definitive claims about internal emotional states based solely on ambiguous expressions.

Research question

Which moments create frustration, anxiety, disappointment, relief, confidence, satisfaction, or delight?

Design inspiration

Remove negative emotional triggers and strengthen meaningful positive experiences.

Example

A user carefully removes a full drip tray, spills wastewater onto the countertop, sighs, and says, "Why does this happen every single time?"
