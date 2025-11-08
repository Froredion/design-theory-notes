import os
import glob
from pathlib import Path
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, HRFlowable
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.pdfgen import canvas
import markdown
from html.parser import HTMLParser
import re

class MarkdownToPDFConverter:
    def __init__(self, output_dir):
        self.output_dir = output_dir
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor='#2C3E50',
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        # Heading 1
        self.styles.add(ParagraphStyle(
            name='CustomHeading1',
            parent=self.styles['Heading1'],
            fontSize=18,
            textColor='#34495E',
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        ))
        
        # Heading 2
        self.styles.add(ParagraphStyle(
            name='CustomHeading2',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor='#34495E',
            spaceAfter=10,
            spaceBefore=10,
            fontName='Helvetica-Bold'
        ))
        
        # Heading 3
        self.styles.add(ParagraphStyle(
            name='CustomHeading3',
            parent=self.styles['Heading3'],
            fontSize=12,
            textColor='#34495E',
            spaceAfter=8,
            spaceBefore=8,
            fontName='Helvetica-Bold'
        ))
        
        # Body text
        self.styles.add(ParagraphStyle(
            name='CustomBody',
            parent=self.styles['BodyText'],
            fontSize=11,
            leading=16,
            alignment=TA_JUSTIFY,
            spaceAfter=10
        ))
        
        # Bullet points
        self.styles.add(ParagraphStyle(
            name='CustomBullet',
            parent=self.styles['BodyText'],
            fontSize=11,
            leading=16,
            leftIndent=20,
            spaceAfter=6
        ))
        
        # Code style
        self.styles.add(ParagraphStyle(
            name='CustomCode',
            parent=self.styles['Code'],
            fontSize=9,
            fontName='Courier',
            leftIndent=20,
            spaceAfter=10,
            spaceBefore=10
        ))
    
    def parse_markdown_to_elements(self, md_content, filename):
        """Parse markdown content and convert to PDF elements"""
        elements = []
        
        # Add document title (filename without extension)
        title = Path(filename).stem
        elements.append(Paragraph(title, self.styles['CustomTitle']))
        elements.append(Spacer(1, 0.3*inch))
        
        # Split content into lines
        lines = md_content.split('\n')
        i = 0
        in_code_block = False
        code_lines = []
        in_list = False
        
        while i < len(lines):
            line = lines[i]
            
            # Handle code blocks
            if line.strip().startswith('```'):
                if in_code_block:
                    # End of code block
                    code_text = '\n'.join(code_lines)
                    code_text = code_text.replace('<', '&lt;').replace('>', '&gt;')
                    elements.append(Paragraph(f'<font name="Courier" size="9">{code_text}</font>', 
                                             self.styles['CustomCode']))
                    code_lines = []
                    in_code_block = False
                else:
                    # Start of code block
                    in_code_block = True
                i += 1
                continue
            
            if in_code_block:
                code_lines.append(line)
                i += 1
                continue
            
            # Skip empty lines
            if not line.strip():
                if not in_list:
                    elements.append(Spacer(1, 0.1*inch))
                i += 1
                continue
            
            # Handle horizontal rules
            if line.strip() in ['---', '***', '___'] or re.match(r'^-{3,}$', line.strip()) or re.match(r'^\*{3,}$', line.strip()) or re.match(r'^_{3,}$', line.strip()):
                elements.append(Spacer(1, 0.1*inch))
                elements.append(HRFlowable(width="100%", thickness=1, color='#CCCCCC', spaceAfter=0.1*inch))
                in_list = False
                i += 1
                continue
            
            # Handle headings
            if line.startswith('# '):
                text = self._clean_text(line[2:])
                elements.append(Paragraph(text, self.styles['CustomHeading1']))
                in_list = False
            elif line.startswith('## '):
                text = self._clean_text(line[3:])
                elements.append(Paragraph(text, self.styles['CustomHeading2']))
                in_list = False
            elif line.startswith('### '):
                text = self._clean_text(line[4:])
                elements.append(Paragraph(text, self.styles['CustomHeading3']))
                in_list = False
            elif line.startswith('#### '):
                text = self._clean_text(line[5:])
                elements.append(Paragraph(text, self.styles['CustomHeading3']))
                in_list = False
            # Handle bullet points
            elif line.strip().startswith('- ') or line.strip().startswith('* '):
                text = self._clean_text(line.strip()[2:])
                bullet_text = f'• {text}'
                elements.append(Paragraph(bullet_text, self.styles['CustomBullet']))
                in_list = True
            # Handle numbered lists
            elif re.match(r'^\d+\.\s', line.strip()):
                text = self._clean_text(re.sub(r'^\d+\.\s', '', line.strip()))
                elements.append(Paragraph(text, self.styles['CustomBullet']))
                in_list = True
            # Handle regular paragraphs
            else:
                text = self._clean_text(line)
                if text:
                    elements.append(Paragraph(text, self.styles['CustomBody']))
                    in_list = False
            
            i += 1
        
        return elements
    
    def _clean_text(self, text):
        """Clean and format text for PDF"""
        # Escape special XML characters first
        text = text.replace('&', '&amp;')
        text = text.replace('<', '&lt;').replace('>', '&gt;')
        
        # Handle bold
        text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
        text = re.sub(r'__(.+?)__', r'<b>\1</b>', text)
        
        # Handle italic
        text = re.sub(r'\*(.+?)\*', r'<i>\1</i>', text)
        text = re.sub(r'_(.+?)_', r'<i>\1</i>', text)
        
        # Handle inline code - escape the content properly
        def replace_code(match):
            code_content = match.group(1)
            # Already escaped, so just wrap in font tag
            return f'<font name="Courier" size="10">{code_content}</font>'
        
        text = re.sub(r'`(.+?)`', replace_code, text)
        
        # Handle links [text](url)
        text = re.sub(r'\[(.+?)\]\((.+?)\)', r'<u>\1</u>', text)
        
        # Re-enable our formatting tags
        text = text.replace('&lt;b&gt;', '<b>').replace('&lt;/b&gt;', '</b>')
        text = text.replace('&lt;i&gt;', '<i>').replace('&lt;/i&gt;', '</i>')
        text = text.replace('&lt;u&gt;', '<u>').replace('&lt;/u&gt;', '</u>')
        text = text.replace('&lt;font', '<font').replace('&lt;/font&gt;', '</font>')
        
        return text
    
    def convert_file(self, md_file_path):
        """Convert a single markdown file to PDF"""
        with open(md_file_path, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # Create output filename
        filename = Path(md_file_path).stem
        output_path = os.path.join(self.output_dir, f"{filename}.pdf")
        
        # Create PDF
        doc = SimpleDocTemplate(
            output_path,
            pagesize=letter,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=72
        )
        
        # Parse markdown and create elements
        elements = self.parse_markdown_to_elements(md_content, filename)
        
        # Build PDF
        doc.build(elements)
        print(f"[OK] Converted: {filename}.pdf")
        return output_path
    
    def convert_all_files(self, input_dir):
        """Convert all markdown files in a directory"""
        md_files = glob.glob(os.path.join(input_dir, "*.md"))
        
        if not md_files:
            print("No markdown files found!")
            return []
        
        print(f"Found {len(md_files)} markdown files to convert...\n")
        
        converted_files = []
        for md_file in sorted(md_files):
            try:
                output_path = self.convert_file(md_file)
                converted_files.append(output_path)
            except Exception as e:
                print(f"[ERROR] Error converting {Path(md_file).name}: {str(e)}")
        
        return converted_files

if __name__ == "__main__":
    # Set up paths
    collections_dir = "Design Theory Notes/Collections"
    output_dir = "Design Theory Notes/Collections_PDF"
    
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Convert all files
    converter = MarkdownToPDFConverter(output_dir)
    converted_files = converter.convert_all_files(collections_dir)
    
    print(f"\n{'='*60}")
    print(f"Conversion complete! {len(converted_files)} PDFs created.")
    print(f"Output directory: {output_dir}")
    print(f"{'='*60}")

