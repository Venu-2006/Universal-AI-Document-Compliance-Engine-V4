class SectionMatcher:
    """
    Matches a paragraph against a logical section
    using keyword matching.
    """

    @staticmethod
    def normalize(text: str) -> str:
        return " ".join(text.lower().split())

    @staticmethod
    def matches(text: str, keywords: list[str]) -> bool:

        text = SectionMatcher.normalize(text)

        return all(
            keyword.lower() in text
            for keyword in keywords
        )