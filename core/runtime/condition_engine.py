from utils.logger import logger


class ConditionEngine:

    def evaluate(self, repository, xml_data):

        logger.info("Evaluating Conditions...")

        results = {}

        for rule in repository.condition_rules:

            expression = rule.expression.strip()

            result = self._evaluate_expression(
                expression,
                xml_data
            )

            results[expression.upper()] = result

            logger.info(f"{expression} -> {result}")

        return results
    def _evaluate_expression(self, expression, xml):

        expression = expression.strip()

        # CUSTOMER_ID exists

        if expression.endswith("exists"):

            tag = expression.replace("exists", "").strip()

            return bool(xml.get(tag))

        # CUSTOMER_ID missing

        if expression.endswith("missing"):

            tag = expression.replace("missing", "").strip()

            return not bool(xml.get(tag))

        # CUSTOMER_TYPE = PREMIUM

        if "=" in expression:

            left, right = expression.split("=")

            left = left.strip()
            right = right.strip()

            return xml.get(left, "") == right

        return False