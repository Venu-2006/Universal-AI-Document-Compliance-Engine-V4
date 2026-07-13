from config.settings import DOCSPEC_PATH
from core.compiler.compiler import DocSpecCompiler
from core.runtime.xml_loader import XMLLoader
from core.runtime.condition_engine import ConditionEngine
DOCSPEC_PATH = r"D:\DocSpecIntelligencePlatform\sample_inputs\docspec\DocSpec - Copy.docx"
PDF_PATH = r"D:\DocSpecIntelligencePlatform\sample_inputs\letters\The Letter.pdf"
XML_PATH = r"D:\DocSpecIntelligencePlatform\sample_inputs\xml\input.xml"
xml_data = XMLLoader().load(XML_PATH)
def main():

    print("=" * 60)
    print("DocSpec Intelligence Platform")
    print("=" * 60)

    compiler = DocSpecCompiler()

    repository, dom, sections = compiler.compile(DOCSPEC_PATH)
    

    print("Document DOM")

    print("-------------------------")

    print(f"Paragraphs : {len(dom.paragraphs)}")

    print(f"Tables     : {len(dom.tables)}")
    print(f"Elements   : {len(dom.elements)}")
    print("\nDetected Sections\n")

    for name, location in sections.items():

        print(f"{name:<45} Paragraph : {location}")

    print("Repository Created Successfully")

    print("Metadata")
    print(repository.metadata_rules)
    print("\nXML Mapping Rules")
    print("-------------------------")

    for rule in repository.xml_mapping_rules:
        print(rule)
    print("Repository")

    print("----------------")

    print(repository)
    print()

    print("XML Validation Rules")

    print("----------------------------")

    for rule in repository.xml_validation_rules:

        print(rule)

        print("\nCompilation Successful")

    print()
    print("Condition Rules")
    print("---------------------")

    for rule in repository.condition_rules:
        print(rule)
    from core.parser.xml_parser import XMLParser

    parser = XMLParser()

    store = parser.parse(XML_PATH)

    print("\nXML Variables")
    print("----------------------")

    for key, value in store.all().items():
        print(f"{key} : {value}")

        print(store.variables)
    engine = ConditionEngine()

    results = engine.evaluate(
        repository,
        xml_data
    )

    print(results)
    print()
    print("Template")
    print("----------------------------")

    for rule in repository.template_rules:

        print(rule)
    from core.runtime.template_engine import TemplateEngine

    engine = TemplateEngine()

    expected_letter = engine.generate(
        repository.template_rules,
        xml_data,
        results
    )

    print()
    print("EXPECTED LETTER")
    print("------------------------------")

    for line in expected_letter:
        print(line)
    from core.parser.generated_letter_parser import GeneratedLetterParser

    parser = GeneratedLetterParser()

    generated_letter = parser.parse(PDF_PATH)

    print("\nGENERATED LETTER")
    print("-------------------------")

    for line in generated_letter:
        print(line)
    from core.runtime.letter_comparator import LetterComparator

    comparator = LetterComparator()

    results = comparator.compare(
        expected_letter,
        generated_letter
    )

    print("\nCOMPARISON RESULTS")
    print("------------------------------")

    for result in results:

        if result["status"] == "FAIL":

            print(f"Line {result['line']}")

            print("Expected :", result["expected"])

            print("Actual   :", result["actual"])

            print()
if __name__ == "__main__":
    main()