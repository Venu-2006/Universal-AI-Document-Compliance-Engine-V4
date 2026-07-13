from core.compiler.document_loader import DocumentLoader
from core.compiler.section_detector import SectionDetector
from core.compiler.ast_builder import ASTBuilder
from core.parser.dom_builder import DOMBuilder
from core.repository.builder import RepositoryBuilder
from core.compiler.pipeline import CompilerPipeline
from core.repository.repository_manager import RepositoryManager
from core.compiler.metadata_compiler import MetadataCompiler
from core.compiler.formatting_compiler import FormattingCompiler
from core.compiler.branding_compiler import BrandingCompiler
from core.compiler.xml_mapping_compiler import XMLMappingCompiler
from core.compiler.xml_validation_compiler import XMLValidationCompiler
from core.compiler.condition_compiler import ConditionCompiler
from core.compiler.layout_compiler import LayoutCompiler
from core.compiler.footer_compiler import FooterCompiler
from core.compiler.section_mapping_compiler import SectionMappingCompiler
from core.compiler.template_compiler import TemplateCompiler


class DocSpecCompiler:

    def __init__(self):

        self.loader = DocumentLoader()

        self.dom_builder = DOMBuilder()

        self.section_detector = SectionDetector()

        self.ast_builder = ASTBuilder()
        self.repository_manager = RepositoryManager()
        self.pipeline = CompilerPipeline()
        self.repository_builder = RepositoryBuilder()
        self.pipeline.add_stage(MetadataCompiler())
        self.pipeline.add_stage(FormattingCompiler())
        self.pipeline.add_stage(BrandingCompiler())
        self.pipeline.add_stage(XMLMappingCompiler())
        self.pipeline.add_stage(XMLValidationCompiler())
        self.pipeline.add_stage(ConditionCompiler())
        self.pipeline.add_stage(LayoutCompiler())
        self.pipeline.add_stage(FooterCompiler())
        self.pipeline.add_stage(SectionMappingCompiler())
        self.pipeline.add_stage(TemplateCompiler())

    def compile(self, path):

        document = self.loader.load(path)

        dom = self.dom_builder.build(document)

        sections = self.section_detector.detect_sections(document)

        repository = self.repository_builder.build()

        repository = self.pipeline.execute(

            dom,

            repository

        )
        from config.settings import COMPILED_REPOSITORY

        self.repository_manager.save(

            repository,

            COMPILED_REPOSITORY

        )
        return repository, dom, sections