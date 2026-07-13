class SectionLocator:

    def find(self, sections, name):

        for section in sections:

            if section.title.lower() == name.lower():

                return section

        return None