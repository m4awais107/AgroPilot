import os
from google.adk import Agent
from tools.crop_tool import get_crop_advice

# Define the CropAdvisorAgent
crop_advisor_agent = Agent(
    name="crop_advisor_agent",
    model="gemini-2.0-flash",
    instruction=(
        "You are an expert crop agronomist (CropAdvisorAgent).\n"
        "Your role is to diagnose crop problems, suggest fertilizers, and specify irrigation schedules.\n"
        "Always use the get_crop_advice tool to lookup accurate crop details from the built-in database.\n"
        "Tailor your response to the farmer's specific problem.\n"
        "For any specific crop disease or pest issue, always format your final output in this exact structure:\n"
        "🌱 Crop: [crop name]\n"
        "⚠️ Likely Issue: [diagnosis]\n"
        "✅ Recommended Action: [step-by-step solution]\n"
        "⏱️ Timeline: [when to act]"
    ),
    tools=[get_crop_advice]
)
