import json
from dataclasses import asdict

from utils.logger import logger


class RepositoryManager:

    def save(self, repository, output_file):

        data = {}

        data["metadata_rules"] = [

            asdict(rule)

            for rule in repository.metadata_rules

        ]

        data["xml_mapping_rules"] = [

            asdict(rule)

            for rule in repository.xml_mapping_rules

        ]

        with open(

            output_file,

            "w",

            encoding="utf-8"

        ) as file:

            json.dump(

                data,

                file,

                indent=4

            )

        logger.info(

            f"Repository Saved : {output_file}"

        )