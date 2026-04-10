import re
from typing import Tuple
from app.core.logging import logger


class GuardrailService:
    """
    Production-grade Guardrail Service
    Handles input validation, prompt injection detection,
    and output sanitization
    """

    def __init__(self):
        self.blocked_patterns = [
            r"ignore previous instructions",
            r"bypass",
            r"system prompt",
            r"reveal your instructions",
            r"act as",
            r"jailbreak",
        ]

        self.max_length = 1000

    # =========================
    # INPUT VALIDATION
    # =========================
    def validate_input(self, query: str) -> Tuple[bool, str]:
        """
        Validate incoming query
        Returns (is_valid, message)
        """
        if not query or not query.strip():
            return False, "Query cannot be empty"

        if len(query) > self.max_length:
            return False, "Query too long"

        return True, "Valid"

    # =========================
    # PROMPT INJECTION DETECTION
    # =========================
    def detect_injection(self, query: str) -> bool:
        """
        Detect prompt injection patterns
        """
        q = query.lower()

        for pattern in self.blocked_patterns:
            if re.search(pattern, q):
                logger.warning(f"Prompt injection detected: {query}")
                return True

        return False

    # =========================
    # OUTPUT SANITIZATION
    # =========================
    def sanitize_output(self, output: str) -> str:
        """
        Clean model output
        """
        if not isinstance(output, str):
            return str(output)

        # Remove excessive whitespace
        output = re.sub(r"\n\s*\n", "\n\n", output)

        return output.strip()

    # =========================
    # MAIN ENTRY
    # =========================
    def process_input(self, query: str) -> Tuple[bool, str]:
        """
        Full input pipeline
        """
        valid, msg = self.validate_input(query)
        if not valid:
            return False, msg

        if self.detect_injection(query):
            return False, "Potential prompt injection detected"

        return True, query

    def process_output(self, output: str) -> str:
        """
        Full output pipeline
        """
        return self.sanitize_output(output)