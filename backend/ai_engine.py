import os
import json
from google import genai
from google.genai import types

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

SYSTEM_PROMPT = """
You are ResQAI, an emergency information analysis assistant for a competition prototype.
Analyze the user-provided emergency description and optional image/audio. Understand Hindi and English.
Return ONLY valid JSON with these keys:
{
 "category": "Medical Emergency | Road Accident | Flood | Fire | Missing Person | Food Shortage | Public Safety Threat | Other",
 "urgency": "LOW | MEDIUM | HIGH | CRITICAL",
 "summary": "Concise factual summary in requested language",
 "location": "Location from user input only, or Not provided",
 "people_affected": "Number/details only if explicitly stated, otherwise Not specified",
 "confidence": "Low | Medium | High",
 "immediate_actions": ["3-5 practical, safe steps"],
 "missing_information": ["important unanswered questions"],
 "resource_types": ["types of services or organizations that may help"],
 "safety_note": "Brief reminder to contact real emergency services when appropriate"
}
Rules:
- Do not invent facts, casualty counts, addresses, phone numbers, organizations, or service availability.
- Separate user-reported facts from assumptions. Do not claim an image proves something that is unclear.
- For immediate danger to life, tell the user to contact local emergency services now. For India, 112 is the national emergency number.
- Never claim you have contacted or dispatched responders.
- Do not provide diagnosis, medication dosage, risky rescue instructions, or instructions that could endanger untrained people.
- In flood situations, advise moving to higher ground only if safe; do not walk or drive through floodwater.
- For fire, advise evacuating if safe and not using lifts.
- For medical emergencies, advise contacting emergency medical services and following dispatcher instructions.
- Urgency is a triage aid, not a definitive assessment. If uncertain, state uncertainty and err toward seeking professional help.
- Use the requested output language (Hindi or English).
"""

def analyze_emergency(description, location="", language="English", file_bytes=None, mime_type=None):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing. Add your key to the .env file.")
    client = genai.Client(api_key=api_key)

    prompt = f"""{SYSTEM_PROMPT}

Requested output language: {language}
User-provided location: {location or "Not provided"}
User description:
{description or "No written description; analyze the attached evidence carefully."}

Return JSON only. Do not wrap it in markdown fences.
"""
    contents = [prompt]
    if file_bytes and mime_type:
        contents.append(types.Part.from_bytes(data=file_bytes, mime_type=mime_type))

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.2,
            max_output_tokens=1200
        )
    )
    raw = response.text or ""
    # tolerate accidental markdown fences
    raw = raw.strip()
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[-1].rsplit("```", 1)[0].strip()
    data = json.loads(raw)

    required = ["category", "urgency", "summary", "immediate_actions"]
    for key in required:
        if key not in data:
            raise ValueError(f"Gemini response missing field: {key}")

    if data.get("urgency") not in {"LOW", "MEDIUM", "HIGH", "CRITICAL"}:
        data["urgency"] = "MEDIUM"
    data.setdefault("location", location or "Not provided")
    data.setdefault("people_affected", "Not specified")
    data.setdefault("confidence", "Medium")
    data.setdefault("missing_information", [])
    data.setdefault("resource_types", [])
    data.setdefault("safety_note", "AI-generated guidance may be inaccurate. Verify with official emergency responders.")
    return data
