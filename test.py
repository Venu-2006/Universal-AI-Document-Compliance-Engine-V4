from core.resolver.section_resolver import SectionResolver

resolver = SectionResolver()

table = resolver.find_table(
    dom,
    ["xml", "mapping"]
)

print(table)