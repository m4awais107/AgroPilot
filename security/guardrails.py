import os
import logging
from logging.handlers import RotatingFileHandler

# Ensure logs directory exists
LOGS_DIR = "logs"
os.makedirs(LOGS_DIR, exist_ok=True)

# Configure logging
log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
logging.basicConfig(
    level=logging.INFO,
    format=log_format,
    handlers=[
        RotatingFileHandler(os.path.join(LOGS_DIR, "app.log"), maxBytes=5 * 1024 * 1024, backupCount=3),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("agropilot.guardrails")

# Rate limit storage: { session_id: request_count }
rate_limit_store = {}

# Simple list of keyword categories to help filter off-topic questions
ON_TOPIC_KEYWORDS = [
    # Crops & plants
    "wheat", "rice", "cotton", "sugarcane", "mango", "tomato", "onion", "crop", "plant", "grow", "harvest", 
    "gandum", "chawal", "kapas", "ganna", "kamad", "aam", "tamatar", "pyaz", "seed", "field", "soil", "dirt", 
    # Farming operations
    "fertilizer", "urea", "dap", "npk", "irrigate", "water", "spray", "pesticide", "insecticide", "fungicide",
    "pest", "weed", "insect", "bug", "disease", "rot", "rust", "wilt", "blight", "yield", "sow", "cultivate",
    # Weather
    "weather", "rain", "temperature", "humidity", "wind", "temp", "storm", "sun", "cloud", "heat", "monsoon",
    # Localities
    "hyderabad", "multan", "sukkur", "lahore", "karachi", "sindh", "punjab", "pakistan",
    # Context words
    "farming", "farmer", "agriculture", "agronomy", "livelihood", "rural"
]

# Words that indicate a high probability of off-topic queries
OFF_TOPIC_KEYWORDS = [
    "crypto", "bitcoin", "blockchain", "stock market", "coding", "programming", "python code", "javascript",
    "essay", "movie", "song", "actor", "game", "minecraft", "politics", "election", "president", "prime minister",
    "recipe", "restaurant", "fashion", "celebrity", "dating", "love", "history", "physics", "math"
]

def check_rate_limit(session_id: str) -> bool:
    """
    Checks if a session has exceeded the maximum of 20 requests.
    Returns True if allowed, False if blocked.
    """
    if not session_id:
        return True
        
    count = rate_limit_store.get(session_id, 0)
    if count >= 20:
        logger.warning(f"Rate limit exceeded for session {session_id}. Count: {count}")
        return False
        
    rate_limit_store[session_id] = count + 1
    return True

def reset_rate_limit(session_id: str):
    """
    Resets the rate limit counter for a session.
    """
    if session_id in rate_limit_store:
        rate_limit_store[session_id] = 0

def is_query_off_topic(message: str) -> bool:
    """
    Quick heuristic check to see if the query is clearly off-topic.
    """
    msg_lower = message.lower().strip()
    
    # Empty messages are off topic / invalid
    if not msg_lower:
        return True

    # 1. Check if it contains explicitly off-topic keywords
    for word in OFF_TOPIC_KEYWORDS:
        if word in msg_lower:
            logger.info(f"Off-topic query blocked (matched off-topic keyword '{word}'): '{msg_lower[:60]}...'")
            return True

    # 2. Check if it lacks any relevant agricultural keyword (only for longer queries)
    # If the user asks something short like "hi" or "hello", let it pass to system prompt.
    if len(msg_lower.split()) > 3:
        has_on_topic_word = any(word in msg_lower for word in ON_TOPIC_KEYWORDS)
        # Also allow general conversational pleasantries
        pleasantries = ["hi", "hello", "hey", "help", "remember", "forget", "clear", "reset", "who are you", "what is this"]
        is_pleasantry = any(p in msg_lower for p in pleasantries)
        
        if not has_on_topic_word and not is_pleasantry:
            logger.info(f"Query flagged as off-topic (no matching farming keywords): '{msg_lower[:60]}...'")
            return True

    return False

def validate_input(message: str, session_id: str) -> tuple[bool, str]:
    """
    Validates user input against safety, length, and rate limit guardrails.
    Returns (is_valid, error_message_or_cleaned_message)
    """
    if not message:
        return False, "Your question cannot be empty. Please ask something about farming or weather."
        
    # Check length limit (Max 500 characters)
    if len(message) > 500:
        logger.warning(f"Input length validation failed. Length: {len(message)}")
        return False, "Your question is too long. Please keep it under 500 characters so I can give you a precise answer."
        
    # Check rate limit (Max 20 requests per session)
    if not check_rate_limit(session_id):
        return False, "You have reached the maximum limit of 20 questions for this session. Please start a new conversation."
        
    # Check topic relevance
    if is_query_off_topic(message):
        return False, "I am specialized in farming, crop diseases, and weather advice. Can I help you with an agricultural or weather question?"
        
    return True, message
