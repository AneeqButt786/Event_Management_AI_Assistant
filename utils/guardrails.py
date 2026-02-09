from agents import GuardrailFunctionOutput

async def event_guardrail(ctx, agent, input_data):
    allowed = ["speaker", "attendee", "registration", "ticketing", "venue", "catering", "accommodation", "transport", "av", "livestream", "technical", "sponsorship", "partner", "partnership", "event"]
    if any(t in input_data.lower() for t in allowed):
        return GuardrailFunctionOutput(output_info={"message": "Input related to event management"}, tripwire_triggered=False)
    return GuardrailFunctionOutput(output_info={"error": "Query not related to event management"}, tripwire_triggered=True)
