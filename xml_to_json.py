import xml.etree.ElementTree as ET
import json

xml_data = """
<student>
    <name>Ashutosh</name>
    <course>CSE</course>
    <year>2</year>
</student>
"""

root = ET.fromstring(xml_data)

student = {}

for child in root:
    student[child.tag] = child.text

json_data = json.dumps(student, indent=4)

print("Converted JSON:")
print(json_data)
