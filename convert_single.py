import sys
import os
sys.path.insert(0, 'Design Theory Notes')
from convert_to_pdf import MarkdownToPDFConverter

# Convert My Take.md to PDF
converter = MarkdownToPDFConverter('Design Theory Notes/MyTake')
converter.convert_file('Design Theory Notes/My Take.md')
print('\n[SUCCESS] MyTake.pdf created in Design Theory Notes/MyTake/')

