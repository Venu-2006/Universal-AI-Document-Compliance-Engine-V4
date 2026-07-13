from utils.logger import logger


class LetterComparator:

    def compare(self, expected_lines, generated_lines):

        logger.info("Comparing Expected Letter with Generated Letter...")

        results = []

        max_lines = max(len(expected_lines), len(generated_lines))

        for i in range(max_lines):

            expected = expected_lines[i] if i < len(expected_lines) else ""
            actual = generated_lines[i] if i < len(generated_lines) else ""

            if expected == actual:
                status = "PASS"
            else:
                status = "FAIL"

            results.append({
                "line": i + 1,
                "status": status,
                "expected": expected,
                "actual": actual
            })

        return results