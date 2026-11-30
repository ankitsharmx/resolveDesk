
CATEGORIES = ["billing", "technical", "account", "other"]


def get_supported_categories():
    """Return the categories supported by the support desk."""
    return CATEGORIES


def validate_classification(category: str, confidence: float):
    """Validate the predicted category and confidence score."""
    if category not in CATEGORIES:
        return False, "Invalid category"

    if not 0 <= confidence <= 1:
        return False, "Confidence must be between 0 and 1"

    return True, "Classification validated"
