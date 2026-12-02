---
topic: geometry/vertex-formats
status: adopted
findings:
- F-0005
adopted: 2026-12-02
---
A geometry stream using vertex format 16 with a stride of 8 bytes contains packed positions rather than two floats, requiring acceleration-structure builders to decode this data as positions (F-0005).
