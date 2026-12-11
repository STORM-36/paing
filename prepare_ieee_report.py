"""Create a working copy of the supplied strict IEEE DOCX template.

The original template is preserved. The copy converts strict OOXML namespace
URIs to the transitional URIs understood by python-docx, without changing the
visible IEEE layout.
"""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


SOURCE = Path(__file__).parents[1] / "conference-template-a4 (1).docx"
WORKING = Path(__file__).with_name("ieee_trade_report_working.docx")


def normalize_template():
    with ZipFile(SOURCE) as source_zip, ZipFile(WORKING, "w", ZIP_DEFLATED) as output_zip:
        for item in source_zip.infolist():
            content = source_zip.read(item.filename)
            if item.filename.endswith((".xml", ".rels")):
                text = content.decode("utf-8")
                replacements = {
                    "http://purl.oclc.org/ooxml/officeDocument/relationships/":
                        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/",
                    "http://purl.oclc.org/ooxml/wordprocessingml/":
                        "http://schemas.openxmlformats.org/wordprocessingml/2006/",
                    "http://purl.oclc.org/ooxml/drawingml/":
                        "http://schemas.openxmlformats.org/drawingml/2006/",
                    "http://purl.oclc.org/ooxml/officeDocument/math":
                        "http://schemas.openxmlformats.org/officeDocument/2006/math",
                }
                for source_uri, target_uri in replacements.items():
                    text = text.replace(source_uri, target_uri)
                content = text.encode("utf-8")
            output_zip.writestr(item, content)
    print(f"Working template written to {WORKING}")


if __name__ == "__main__":
    normalize_template()
