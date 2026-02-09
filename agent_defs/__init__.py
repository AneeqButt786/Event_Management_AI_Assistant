from agents import Agent, InputGuardrail
from services.schemas import EventOutput
from utils.guardrails import event_guardrail

speaker_coordination_agent = Agent(name="Speaker Coordinator Agent", instructions="Handles speaker schedules, bios, presentation slots, requirements.", output_type=EventOutput, model="gpt-4o-mini")
attendee_support_agent = Agent(name="Attendee Support Agent", instructions="Assist with registration, ticketing, attendee inquiries.", output_type=EventOutput, model="gpt-4o-mini")
logistics_agent = Agent(name="Logistics Agent", instructions="Manage venue, catering, accommodation, transport.", output_type=EventOutput, model="gpt-4o-mini")
technical_support_agent = Agent(name="Technical Support Agent", instructions="Address AV, livestreaming, technical issues.", output_type=EventOutput, model="gpt-4o-mini")
sponsorship_agent = Agent(name="Sponsorship Agent", instructions="Provide sponsorship packages, branding, partnership info.", output_type=EventOutput, model="gpt-4o-mini")

input_guardrail = InputGuardrail(guardrail_function=event_guardrail)

triage_agent = Agent(
    name="Event Triage Agent",
    instructions="Route: Speaker Coordinator for speaker questions, Attendee Support for registration/ticketing, Logistics for venue/catering, Technical Support for AV/livestream, Sponsorship for sponsorship.",
    handoffs=[speaker_coordination_agent, attendee_support_agent, logistics_agent, technical_support_agent, sponsorship_agent],
    input_guardrails=[input_guardrail],
    model="gpt-4o-mini",
)
