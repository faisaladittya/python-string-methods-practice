def process_contact_info(email, messy_name, messy_email, phone, full_address, employee_code):
    at_position = email.find('@')
    username = email[:at_position] if at_position != -1 else ''
    has_at = '@' in email
    has_com = '.com' in email

    print(f'Email: {email}')
    print(f'Position of @: {at_position}')
    print(f'Username: {username}')
    print(f'Has @ symbol: {has_at}')
    print(f'Has .com: {has_com}')

    clean_name = messy_name.strip().title()
    print(f"Original name: '{messy_name}'")
    print(f"Cleaned name: '{clean_name}'")

    clean_email = messy_email.strip().lower()
    print(f"Original email: '{messy_email}'")
    print(f"Cleaned email: '{clean_email}'")

    name_badge = clean_name.upper()
    print(f'Name badge: {name_badge}')

    at_pos = clean_email.find('@')
    email_user = clean_email[:at_pos] if at_pos != -1 else clean_email
    print(f'Email: {clean_email}')
    print(f'Username: {email_user}')

    display_name = email_user.replace('.', ' ').title()
    print(f'Display name: {display_name}')

    phone_clean = phone.replace('-', '')
    print(f'Phone with dashes: {phone}')
    print(f'Phone without dashes: {phone_clean}')

    address_parts = full_address.split(', ')
    rejoined = ' | '.join(address_parts)
    print(f'Address parts: {address_parts}')
    print(f'Rejoined: {rejoined}')

    starts_with_emp = employee_code.startswith('EMP')
    ends_with_com = clean_email.endswith('.com')
    print(f'Code: {employee_code}')
    print(f'Starts with EMP: {starts_with_emp}')
    print(f'Clean email: {clean_email}')
    print(f'Ends with .com: {ends_with_com}')

    dot_count = clean_email.count('.')
    dash_count = employee_code.count('-')
    print(f'Dots in email: {dot_count}')
    print(f'Dashes in code: {dash_count}')


if __name__ == '__main__':
    process_contact_info(
        email='alice.johnson@company.com',
        messy_name='  sARaH dAVis  ',
        messy_email='  SARAH.DAVIS@COMPANY.COM  ',
        phone='123-456-7890',
        full_address='123 Main Street, Springfield, IL',
        employee_code='EMP-2024-SD',
    )