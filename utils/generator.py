def generate_element_info(element):

    return f"""
# ⚛ {element['name']} ({element['symbol']})

### Basic Information

| Property | Value |
|----------|-------|
| Atomic Number | {element['number']} |
| Category | {element['category'].title()} |
| Atomic Mass | {element['atomic_mass']} |
| Phase | {element['phase']} |
| Period | {element['period']} |
| Group | {element['group']} |

---

### Description

{element['summary']}
"""