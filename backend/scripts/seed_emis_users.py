import os, sys, django
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from api.models import User

employees = [
    ('Abinaya J',        'abinaya.j@tnschools.gov.in',         'developer', '8807303748'),
    ('Abishek J',        'abishek.j@tnschools.gov.in',         'manager',   '7598110327'),
    ('Abishek M',        'abishek.m@tnschools.gov.in',         'developer', '9843840085'),
    ('Antony Divine Raj','antonydivineraj_l@tnscertasan.com',  'manager',   '8667544962'),
    ('Arthi',            'arthi.s@tnschools.gov.in',           'developer', '6383528989'),
    ('Ayyanar M',        'ayyanar.m@tnschools.gov.in',         'developer', '9514951821'),
    ('Balaji P',         'balaji.p@tnschools.gov.in',          'developer', '9533678377'),
    ('Chandra sekar',    'chandrasekar.a@tnschools.gov.in',    'developer', '9650774214'),
    ('Dheepeshvaran M',  'dheepesh.m@tnschools.gov.in',        'developer', '7010970988'),
    ('Dinesh R',         'dinesh.r@tnschools.gov.in',          'developer', '6383318692'),
    ('G. Shalini',       'shalini.g@tnschools.gov.in',         'developer', '9444814466'),
    ('Gokul',            'gokul.r@tnschools.gov.in',           'developer', '6369076404'),
    ('Gunaseelan Peter S','peter.s@tnschools.gov.in',          'manager',   '9488170731'),
    ('Gunasekar',        'gunasekar.s@tnschools.gov.in',       'developer', '9600181140'),
    ('J. Jones Praveen', 'jonespraveen.j@tnschools.gov.in',    'manager',   '8870426968'),
    ('Janani',           'jananimano@tnschools.gov.in',        'developer', '8015279556'),
    ('Jeevitha M',       'jeevithasheer@gmail.com',            'manager',   '8940973882'),
    ('JeyaMuragan',      'jeyamurugan.v@tnschools.gov.in',     'developer', '9384335302'),
    ('Kamal T',          'kamal.t@tnschools.gov.in',           'developer', '7550017358'),
    ('Karthik s',        'mail2karthick1810@gmail.com',        'developer', '9841955338'),
    ('Kavin T',          'kavin.kt@tnschools.gov.in',          'developer', '9597200811'),
    ('Kolanchiyappa',    'kolanchiyappa@tnschools.gov.in',     'developer', '7867833504'),
    ('Logeshwari N',     'logeshwari.n@tnschools.gov.in',      'developer', '8838911259'),
    ('Manoj Kumar R',    'manojkumar.r@tnschools.gov.in',      'manager',   '9994393383'),
    ('Manoj P A',        'manojprabhhu.pa@tnschools.gov.in',   'developer', '9943935818'),
    ('Mary Jerine G',    'maryjerine.g@tnschools.gov.in',      'manager',   '7339032398'),
    ('Maxwell',          'maxwell.dj@tnschools.gov.in',        'manager',   '9486007546'),
    ('Mathanagopal R',   'mathanagopal.r@tnschools.gov.in',    'developer', '9943893895'),
    ('Mohana krishnan',  'mohanakrishnan.s@tnschools.gov.in',  'manager',   '9042873207'),
    ('Mohanapriya k',    'mohanapriyamat@tnschools.gov.in',    'developer', '8248324977'),
    ('Mohanraj M',       'mohanraj.m@tnschools.gov.in',        'developer', '8122103693'),
    ('Narender Naidu',   'narendernaidu.k@tnschools.gov.in',   'developer', '8374945814'),
    ('NirmalKumar M',    'nirmalkumar.m@tnschools.gov.in',     'developer', '9488181595'),
    ('Prabath K',        'prabathk.k@tnschools.gov.in',        'developer', '9342309390'),
    ('Roshan Lal',       'roshanlal.b.s@tnschools.gov.in',     'developer', '9487385589'),
    ('Santhoshini S',    'santhoshini_s@tnschools.gov.in',     'developer', '8072000492'),
    ('Saranraj S',       'saranraj.s@tnschools.gov.in',        'developer', '8667791563'),
    ('Saraswathi B',     'Saraswathi@tnschools.gov.in',        'manager',   '9361269557'),
    ('Selva kumar B',    'selvakumar.b@tnschools.gov.in',      'developer', '9585224282'),
    ('Sreethanya',       'sreethanya.v@tnschools.gov.in',      'developer', '9095401401'),
    ('Subash R',         'subash.r@tnschools.gov.in',          'developer', '7708422272'),
    ('Subash Pandian M', 'subashpandian.m@tnschools.gov.in',   'developer', '9940966073'),
    ('Subash Sharan M',  'subashsharan.m@tnschools.gov.in',    'developer', '9677496409'),
    ('Sudhakar T V',     'sudhahar.tv@tnschools.gov.in',       'developer', '9787885484'),
    ('Suhasini S',       'suhasini.s@tnschools.gov.in',        'manager',   '8098821577'),
    ('Sundar',           'sundar.p@tnschools.gov.in',          'developer', '9042427855'),
    ('Thilak Ram',       'thilak.r@tnschools.gov.on',          'developer', '9443156005'),
    ('Thirunavukkarasu B','thirunavukkarasu.b@tnschools.gov.in','developer', '9442667854'),
    ('Vaishali Baskar',  'vaishalinaidu286@gmail.com',         'developer', '9677962062'),
    ('Vaseekaran',       'vaseekaran.r@tnschools.gov.in',      'manager',   '9100799886'),
    ('Vijaya Kumar S',   'vijayakumar.s@tnschools.gov.in',     'developer', '8778101099'),
    ('Vinothini J',      'vinothini.j@tnschools.gov.in',       'developer', '9791596043'),
    ('Yasar Arafath J',  'yasar_arafath@tnschools.gov.in',     'manager',   '7868099636'),
    ('Yuvanesh B',       'yuvanesh.r@tnschools.gov.in',        'developer', '7092542708'),
    ('Bhoomija S V',     'bhoomija.s@tnschools.gov.in',        'developer', '9943163374'),
    ('Aadhithya K',      'aadhithya.k@tnschools.gov.in',       'developer', '7603936963'),
    ('Sneha K',          'sneha.k@tnschools.gov.in',           'developer', '9566825717'),
    ('Kandhan S',        'kandhan.s@tnschools.gov.in',         'developer', '9003470349'),
    ('Varun',            'varun.m@tnschools.gov.in',           'admin',     '9841329481'),
]

created = skipped = 0
for name, email, role, phone in employees:
    if User.objects.filter(email__iexact=email).exists():
        skipped += 1
        continue
    parts = name.strip().split(' ', 1)
    first, last = parts[0], parts[1] if len(parts) > 1 else ''
    base = email.split('@')[0].lower().replace('.', '_').replace('-', '_')
    username, i = base, 1
    while User.objects.filter(username=username).exists():
        username = f'{base}_{i}'; i += 1
    is_staff = role == 'admin'
    User.objects.create_user(
        username=username, email=email, password='password',
        first_name=first, last_name=last,
        role=role, phone=phone,
        is_staff=is_staff, is_superuser=is_staff,
    )
    created += 1
    print(f'  Created: {name} ({role})')

print(f'\nDone — Created: {created}, Skipped: {skipped}')
