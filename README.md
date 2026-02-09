# Event Management AI Assistant

## Overview

Intelligent event management: attendee queries, speaker coordination, logistics, sponsor inquiries. Specialized agents with input guardrails for event-related queries only.

## Features

- Speaker Coordinator, Attendee Support, Logistics, Technical Support, Sponsorship agents
- Input guardrail (event topics only)
- Chainlit chat UI

## Tech Stack

Python 3.12+, OpenAI Agents SDK, Chainlit, Pydantic, python-dotenv

## Setup

1. cd Event_Management_AI_Assistant
2. pip install -r requirements.txt
3. Copy .env.example to .env and set OPENAI_API_KEY

## Run Commands

chainlit run app.py
