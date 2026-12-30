import random
random.seed(7)
fields = ["city","street","zip","company","position","department","note","source","manager","segment","region","channel","status","priority","language"]
out = ['"""CRM contact utilities (legacy). Do not split this module: imported by 40+ scripts."""', "import re", ""]
for i in range(150):
    f = random.choice(fields); g = random.choice(fields)
    out += [f"def clean_{f}_{i}(value):", f'    """Normalize {f} field, variant {i}."""', "    if value is None:", "        return ''",
            "    value = str(value).strip()", f"    if len(value) > {random.randint(40,200)}:", f"        value = value[:{random.randint(40,200)}]",
            f"    value = re.sub(r'\\s+', ' ', value)", f"    if value.lower() in ('n/a', 'none', '-', '{g}'):", "        return ''",
            "    return value", "",
            f"def {f}_matches_{i}(a, b):", f"    return clean_{f}_{i}(a).lower() == clean_{f}_{i}(b).lower()", ""]
    if i == 97:
        out += [
"def normalize_phone(raw):",
'    """Russian phone to +7XXXXXXXXXX. Accepts 8XXXXXXXXXX, 7XXXXXXXXXX, +7..., 10 digits without prefix; returns None if invalid."""',
"    if not raw:",
"        return None",
"    digits = re.sub(r'\\D', '', str(raw))",
"    if len(digits) == 11 and digits[0] == '7':",
"        digits = digits[1:]",
"    elif len(digits) == 10 and digits[0] == '8':",
"        digits = digits[1:]",
"    if len(digits) != 10:",
"        return None",
"    return '+7' + digits",
"",
"def normalize_email(raw):",
"    if not raw:",
"        return None",
"    raw = str(raw).strip().lower()",
"    return raw if re.fullmatch(r'[^@\\s]+@[^@\\s]+\\.[a-z]{2,}', raw) else None",
""]
    if i == 120:
        out += [
"def format_contact(c):",
'    """Card line: \'Name <email> phone\', skipping missing parts."""',
"    parts = [str(c.get('name', '')).strip()]",
"    email = normalize_email(c.get('email'))",
"    if email:",
"        parts.append(f'<{email}>')",
"    phone = normalize_phone(c.get('phone'))",
"    if phone:",
"        parts.append(phone)",
"    return ' '.join(p for p in parts if p)",
"",
"def dedupe_contacts(contacts):",
'    """Drop contacts whose normalized phone or email was already seen; keep first."""',
"    seen, out = set(), []",
"    for c in contacts:",
"        keys = {k for k in (normalize_phone(c.get('phone')), normalize_email(c.get('email'))) if k}",
"        if keys & seen:",
"            continue",
"        seen |= keys",
"        out.append(c)",
"    return out",
""]
open("repo/crm.py", "w").write("\n".join(out) + "\n")
