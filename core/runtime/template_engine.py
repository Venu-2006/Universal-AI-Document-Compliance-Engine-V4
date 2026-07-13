import re

from utils.logger import logger


class TemplateEngine:

    def generate(
        self,
        template_rules,
        xml_data,
        condition_results
    ):

        logger.info("Generating Expected Letter...")

        output = []

        # ---------------------------------------------------
        # Stack to support nested IFs
        # Each entry:
        # {
        #     "condition": bool,
        #     "execute": bool,
        #     "else_seen": bool
        # }
        # ---------------------------------------------------

        execution_stack = []

        for rule in template_rules:

            text = rule.text.strip()

            if not text:
                continue

            upper = text.upper()

            # ==================================================
            # <IF ...>
            # ==================================================

            if upper.startswith("<IF"):

                expression = text[3:-1].strip()

                result = condition_results.get(
                        expression.upper(),
                        False
                    )

                logger.info(
                    f"IF [{expression}] -> {result}"
                )

                execution_stack.append({
                    "condition": result,
                    "execute": result,
                    "else_seen": False
                })

                continue

            # ==================================================
            # <ELSE>
            # ==================================================

            if upper == "<ELSE>":

                if execution_stack:

                    current = execution_stack[-1]

                    if not current["else_seen"]:

                        current["else_seen"] = True

                        current["execute"] = not current["condition"]

                continue

            # ==================================================
            # </IF>
            # ==================================================

            if upper == "</IF>":

                if execution_stack:

                    execution_stack.pop()

                continue

            # ==================================================
            # Should this line execute?
            # ==================================================

            execute = True

            for block in execution_stack:

                if not block["execute"]:
                    execute = False
                    break

            if not execute:
                continue

            # ==================================================
            # Replace XML Variables
            # ==================================================

            text = self.replace_variables(
                text,
                xml_data
            )

            output.append(text)

        logger.info(
            f"Generated {len(output)} Expected Lines"
        )

        return output

    # =========================================================

    def replace_variables(
        self,
        text,
        xml_data
    ):

        matches = re.findall(
            r"<(.*?)>",
            text
        )

        for variable in matches:

            if variable in xml_data:

                text = text.replace(
                    f"<{variable}>",
                    str(xml_data[variable])
                )

        return text