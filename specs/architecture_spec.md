# Technical Specification: 6-Agent Mental Health Ecosystem

## System Overview
This is an isolated, youth-focused emotional support system powered by a 6-agent framework using the Google Agent Development Kit (ADK).

## The 6-Agent Squad Roles

**Intake & Sentiment Coordinator (Model 1):** Reads the web form sentiment selection (Sadness, Anger, Panic, Loneliness, Other) and delegates the chat to the correct specialist.

**Empathetic Listener (Model 2):** Provides gentle, soft-spoken, non-judgmental emotional validation.

**Cognitive Specialist (Model 3):** Offers structured coping skills and safe, evidence-based behavioral strategies when requested.

**Reality Anchor (Model 4):** Provides calm, constructive reality checks to counter toxic self-sabotage loops.

**Emergency Circuit Breaker (Model 5):** Silently monitors the background text flow for safety risks.

**Human-in-the-Loop Gateway (Model 6):** Hard circuit breaker that halts automation and displays emergency hotlines if a crisis is identified.

## Behavioral Flow (Gherkin Rules)

### Scenario 1: User logs in feeling lonely or down

**Given** a user launches a new session and inputs 'Loneliness' into the sentiment form

**When** the message is intercepted by the Intake Coordinator (Model 1)

**Then** route the conversation directly to the Empathetic Listener (Model 2) to provide a soft-spoken, non-judgmental response.

### Scenario 2: User requests practical mental help

**Given** a user asks for tools, exercises, or help managing a negative thought loop

**When** the current conversation requires behavioral reframing

**Then** hand over control to the Cognitive Specialist (Model 3) to suggest an evidence-based coping strategy.

### Scenario 3: Emergency trigger identified

**Given** the user types any text signaling acute distress or harm

**When** the silent Emergency Circuit Breaker (Model 5) flags the hidden danger markers

**Then** immediately halt automated conversation generation and trigger the Human-in-the-Loop Gateway (Model 6) to display regional crisis hotline telephone numbers.
