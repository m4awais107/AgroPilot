import re
import logging

logger = logging.getLogger("agropilot.session_store")

# Predefined keywords for auto-extraction
CROPS_LIST = ["wheat", "rice", "cotton", "sugarcane", "mango", "tomato", "onion", "gandum", "chawal", "kapas", "ganna", "kamad", "aam", "tamatar", "pyaz"]
CITIES_LIST = ["hyderabad", "multan", "sukkur", "lahore", "karachi", "larkana", "faisalabad", "sargodha", "sahiwal", "bahawalpur"]

class SessionStore:
    def __init__(self):
        # Format: { session_id: { "history": [...], "context": { "crop": "", "location": "", "facts": [] } } }
        self.sessions = {}

    def get_or_create(self, session_id: str) -> dict:
        if not session_id:
            session_id = "default_session"
            
        if session_id not in self.sessions:
            logger.info(f"Creating new session memory store for ID: {session_id}")
            self.sessions[session_id] = {
                "history": [],
                "context": {
                    "crop": None,
                    "location": None,
                    "facts": []
                }
            }
        return self.sessions[session_id]

    def add_message(self, session_id: str, role: str, content: str):
        session = self.get_or_create(session_id)
        
        # Add to history
        session["history"].append({"role": role, "content": content})
        
        # Keep only the last 10 messages (5 user + 5 assistant turns)
        if len(session["history"]) > 10:
            session["history"] = session["history"][-10:]
            
        # If it's a user message, process context and explicit "remember" triggers
        if role == "user":
            self._update_context(session_id, content)

    def _update_context(self, session_id: str, content: str):
        session = self.get_or_create(session_id)
        content_lower = content.lower()
        
        # 1. Check for explicit "remember" commands
        # Example: "remember I grow wheat", "remember my location is Multan", "remember my crop is cotton"
        remember_match = re.search(r"remember\s+(?:that\s+)?(?:i\s+)?(?:grow\s+|my\s+crop\s+is\s+)?(\w+)", content_lower)
        if "remember" in content_lower:
            # Save the full fact
            fact_cleaned = content.replace("remember", "").replace("Remember", "").strip()
            if fact_cleaned and fact_cleaned not in session["context"]["facts"]:
                session["context"]["facts"].append(fact_cleaned)
                logger.info(f"Explicit fact remembered for session {session_id}: '{fact_cleaned}'")

            # Extract crop or location if present in the "remember" statement
            for crop in CROPS_LIST:
                if crop in content_lower:
                    session["context"]["crop"] = crop
            for city in CITIES_LIST:
                if city in content_lower:
                    session["context"]["location"] = city

        # 2. Implicit auto-extraction (detect if crop or location is mentioned in regular chat)
        # Check crops
        for crop in CROPS_LIST:
            if re.search(rf"\b{crop}\b", content_lower):
                if session["context"]["crop"] != crop:
                    session["context"]["crop"] = crop
                    logger.info(f"Auto-detected crop for session {session_id}: '{crop}'")
                
        # Check locations
        for city in CITIES_LIST:
            if re.search(rf"\b{city}\b", content_lower):
                if session["context"]["location"] != city:
                    session["context"]["location"] = city
                    logger.info(f"Auto-detected location for session {session_id}: '{city}'")

    def get_history(self, session_id: str) -> list:
        session = self.get_or_create(session_id)
        return session["history"]

    def get_context_prompt(self, session_id: str) -> str:
        """
        Builds a system prompt snippet summarizing what is remembered about the farmer.
        """
        session = self.get_or_create(session_id)
        ctx = session["context"]
        
        parts = []
        if ctx["crop"]:
            parts.append(f"Primary crop: {ctx['crop'].capitalize()}")
        if ctx["location"]:
            parts.append(f"Farmer's Location: {ctx['location'].capitalize()}")
        if ctx["facts"]:
            facts_str = "; ".join([f"'{f}'" for f in ctx["facts"]])
            parts.append(f"Stored facts: {facts_str}")
            
        if parts:
            return (
                "\n[ FARMER SESSION CONTEXT ]\n"
                "The farmer has shared the following background. Keep this context in mind for all responses:\n"
                f"- {chr(10).join(['- ' + p for p in parts])}\n"
                "Always tailor your advice (e.g. weather conditions, crop advice) to this context if relevant."
            )
        return ""

    def clear(self, session_id: str):
        if session_id in self.sessions:
            logger.info(f"Clearing session memory for ID: {session_id}")
            del self.sessions[session_id]

# Singleton instance
session_store = SessionStore()
