from utils.logger import logger


class CompilerPipeline:

    def __init__(self):

        self.stages = []

    def add_stage(self, stage):

        self.stages.append(stage)

    def execute(self, dom, repository):

        logger.info("Starting Compiler Pipeline...")

        for stage in self.stages:

            logger.info(f"Executing : {stage.__class__.__name__}")

            stage.compile(dom, repository)

        logger.info("Compiler Pipeline Completed")

        return repository