"""Application-level exceptions."""


class LLMConfigurationError(RuntimeError):
    """Raised when the selected provider is not configured correctly."""


class LLMProviderError(RuntimeError):
    """Raised when an external provider request fails."""
