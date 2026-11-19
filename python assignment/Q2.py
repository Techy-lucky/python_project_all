def clean_customer(raw):
    parts = raw.split(';')
    if len(parts) != 4:
        return None
    
    name = parts[0].strip()
    email = parts[1].strip()
    phone = parts[2].strip()
    city = parts[3].strip()

    # A. Clean Name & City
    name_words = name.split()
    if not name_words:
        return None
    for word in name_words:
        if not word.isalpha():
            return None
    clean_name = " ".join([w.title() for w in name_words])

    if not city:
        return None
    clean_city = city.title()

    # B. Clean Email[cite: 3, 4]
    email = email.lower()
    if email.count('@') != 1:
        return None
    
    username, domain = email.split('@')
    if not username or '.' not in domain:
        return None
    if domain.startswith('.') or domain.endswith('.'):
        return None
    clean_email = email

    # C. Clean Phone
    phone = phone.replace(" ", "").replace("-", "")
    if phone.startswith("+91"):
        phone = phone[3:]
    elif len(phone) == 12 and phone.startswith("91"):
        phone = phone[2:]
        
    if len(phone) != 10 or not phone.isdigit():
        return None
    if phone[0] not in ['6', '7', '8', '9']:
        return None
    clean_phone = phone

    return {
        'name': clean_name,
        'email': clean_email,
        'phone': clean_phone,
        'city': clean_city
    }

lines = [
    'asha VERMA; ASHA.V@Example.COM; +91 98765-43210;pune',
    'ravi kumar;ravi@@corp.in;9123456780;Mumbai',
    'meera;meera@mail;9123456780;Delhi',
    'john doe; john@x.org; 12345; Goa',
    'Neha Rao;neha.rao@firm.co.in; 919876501234;nashik',
    'amit amit@site.com;9876543210'
]

rejected = 0
for line in lines:
    res = clean_customer(line)
    if res is not None:
        # Standard dynamic print
        print(res)
    else:
        rejected += 1

print(f"Rejected: {rejected}")