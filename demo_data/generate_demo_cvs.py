"""Generate five synthetic, text-based demo CV PDFs using only Python's standard library.
Run from the repository root: python demo_data/generate_demo_cvs.py
No database, API, network, or third-party library is used.
"""
from pathlib import Path
import textwrap


CVS = [
    {
        "file": "01_backend_junior.pdf",
        "name": "Nguyen An Demo",
        "role": "Junior Backend Developer",
        "email": "backend.candidate@example.com",
        "location": "Ha Noi, Viet Nam",
        "sections": [
            ("PROFESSIONAL SUMMARY", [
                "Backend developer with 1.5 years of experience building Python APIs and SQL databases. Seeking a junior backend position in a product team.",
            ]),
            ("TECHNICAL SKILLS", [
                "Python | intermediate | 1.5 years: API development, validation, and application logic.",
                "SQL | intermediate | 1.5 years: joins, relational schema design, and transactions.",
                "Git | intermediate | 1.5 years: branches, pull requests, and code review.",
                "FastAPI | beginner | 0.2 years: basic routing and request validation in a small practice project.",
            ]),
            ("WORK EXPERIENCE", [
                "Junior Backend Developer | Fictional Lotus Software | January 2025 - June 2026",
                "Built internal inventory endpoints with Python; implemented input validation and SQL queries. Collaborated through Git pull requests and reviewed changes with teammates.",
            ]),
            ("PROJECTS", [
                "Inventory API | Python, SQL, Git | 2025: Implemented product search, stock updates, pagination, and basic tests for a student retail system.",
                "Task API Practice | FastAPI | 2026: Built a small CRUD service while learning request schemas and API documentation.",
            ]),
            ("EDUCATION", [
                "Bachelor of Software Engineering | Fictional North Technology University | 2021 - 2025 | GPA: 3.2/4.0",
            ]),
            ("ADDITIONAL INFORMATION", [
                "Available for junior backend roles. Comfortable communicating implementation details and accepting code review feedback.",
            ]),
        ],
    },
    {
        "file": "02_frontend_react.pdf",
        "name": "Tran Binh Demo",
        "role": "Frontend React Developer",
        "email": "frontend.candidate@example.com",
        "location": "Da Nang, Viet Nam | Open to remote work",
        "sections": [
            ("PROFESSIONAL SUMMARY", [
                "Frontend developer with 2 years of experience creating responsive web interfaces. Strong practical JavaScript and React skills; currently developing basic TypeScript proficiency.",
            ]),
            ("TECHNICAL SKILLS", [
                "JavaScript | advanced | 2 years: asynchronous requests, reusable modules, and browser events.",
                "React | intermediate | 2 years: hooks, component composition, forms, and API integration.",
                "HTML | advanced | 2 years: semantic structure and accessible forms.",
                "CSS | intermediate | 2 years: responsive layouts, flexbox, and grid.",
                "TypeScript | beginner | 0.2 years: simple interfaces and basic component prop types.",
                "Git | intermediate | 2 years: collaborative development and feature branches.",
            ]),
            ("WORK EXPERIENCE", [
                "Frontend Developer | Fictional Pixel Studio | July 2024 - June 2026",
                "Developed customer portal screens and reusable React components. Integrated REST endpoints, implemented loading and error states, and improved keyboard navigation.",
            ]),
            ("PROJECTS", [
                "Customer Portal | React, JavaScript, HTML, CSS | 2025: Built account screens, searchable order lists, and responsive forms.",
                "Typed Form Practice | React, TypeScript | 2026: Added basic type definitions to a small contact form.",
            ]),
            ("EDUCATION", [
                "Bachelor of Information Technology | Fictional Central Digital University | 2020 - 2024 | GPA: 3.3/4.0",
            ]),
        ],
    },
    {
        "file": "03_data_analyst_intern.pdf",
        "name": "Le Chi Demo",
        "role": "Data Analyst Intern",
        "email": "data.candidate@example.com",
        "location": "Da Nang, Viet Nam",
        "sections": [
            ("PROFESSIONAL SUMMARY", [
                "Final-year information systems student seeking a data analyst internship. Completed academic projects using SQL and Excel. No full-time professional experience.",
            ]),
            ("TECHNICAL SKILLS", [
                "SQL | beginner | 0.5 years of academic practice: SELECT, GROUP BY, joins, and data checks.",
                "Excel | intermediate | 1 year of academic practice: pivot tables, lookup formulas, data cleaning, and charts.",
                "Statistics | beginner | 0.5 years of coursework: descriptive measures and interpreting distributions.",
            ]),
            ("ACADEMIC PROJECTS", [
                "Retail Sales Analysis | SQL, Excel | February 2026 - May 2026",
                "Cleaned a synthetic sales dataset, queried monthly revenue by category, and summarized product trends with spreadsheet reports. Documented missing values and data quality assumptions.",
                "Student Survey Report | Excel, Statistics | 2025: Summarized anonymous survey responses using frequency tables and descriptive statistics.",
            ]),
            ("EDUCATION", [
                "Bachelor of Information Systems | Fictional Coastal University | 2022 - 2026 | Expected graduation: December 2026 | GPA: 3.4/4.0",
                "Relevant coursework: Database Systems, Business Reporting, Introductory Statistics.",
            ]),
            ("ACTIVITIES", [
                "Student Data Club | 2025 - 2026: Presented spreadsheet findings and collaborated on small academic reporting tasks.",
            ]),
        ],
    },
    {
        "file": "04_machine_learning_engineer.pdf",
        "name": "Pham Duy Demo",
        "role": "Machine Learning Engineer",
        "email": "ml.candidate@example.com",
        "location": "Ho Chi Minh City, Viet Nam",
        "sections": [
            ("PROFESSIONAL SUMMARY", [
                "Machine learning engineer with 3 years of experience building classification pipelines and evaluating models. Advanced Python skills with intermediate machine learning and TensorFlow experience.",
            ]),
            ("TECHNICAL SKILLS", [
                "Python | advanced | 3 years: data processing, reusable training scripts, and model services.",
                "Machine Learning | intermediate | 3 years: supervised learning, cross-validation, and error analysis.",
                "TensorFlow | intermediate | 2 years: training and evaluating small neural networks.",
                "SQL | intermediate | 2 years: preparing datasets and querying evaluation records.",
                "Docker | beginner | 0.5 years: packaging a local model inference service.",
                "Git | intermediate | 3 years: experiment code review and release branches.",
            ]),
            ("WORK EXPERIENCE", [
                "Machine Learning Engineer | Fictional Insight Research | July 2023 - June 2026",
                "Prepared labeled datasets and trained classification baselines. Compared models using precision, recall, and F1 on held-out data. Investigated failure cases and documented dataset limitations.",
            ]),
            ("PROJECTS", [
                "Support Ticket Classifier | Python, Machine Learning, TensorFlow, SQL | 2025: Built reproducible training and evaluation pipelines for synthetic support tickets.",
                "Local Model Service | Python, Docker | 2026: Packaged a small inference endpoint and added validation for input payloads.",
            ]),
            ("EDUCATION", [
                "Bachelor of Computer Science | Fictional Southern Science University | 2019 - 2023 | GPA: 3.5/4.0",
            ]),
        ],
    },
    {
        "file": "05_devops_engineer.pdf",
        "name": "Vo Giang Demo",
        "role": "DevOps Engineer",
        "email": "devops.candidate@example.com",
        "location": "Ha Noi, Viet Nam | Open to remote work",
        "sections": [
            ("PROFESSIONAL SUMMARY", [
                "Infrastructure engineer with 2 years of experience maintaining Linux services and container-based deployments. Familiar with basic Kubernetes administration in a local learning cluster.",
            ]),
            ("TECHNICAL SKILLS", [
                "Linux | intermediate | 2 years: service management, logs, permissions, and shell operations.",
                "Docker | intermediate | 2 years: images, containers, networking, and Compose deployments.",
                "Git | intermediate | 2 years: release branches and collaborative infrastructure changes.",
                "Kubernetes | beginner | 0.2 years: local deployments, services, and basic pod troubleshooting.",
                "Python | beginner | 0.5 years: small automation scripts and log parsing.",
                "CI/CD | intermediate | 1 year: automated checks and deployment workflows.",
            ]),
            ("WORK EXPERIENCE", [
                "Infrastructure Engineer | Fictional Bridge Systems | July 2024 - June 2026",
                "Maintained Linux application hosts, reviewed deployment logs, and packaged services with Docker. Helped document recovery procedures and checked application health after releases.",
            ]),
            ("PROJECTS", [
                "Container Deployment Lab | Linux, Docker, Git, CI/CD | 2025: Automated checks and deployed a small web service with environment-specific configuration.",
                "Local Cluster Practice | Kubernetes | 2026: Created basic deployments and services and investigated failed pods in a local training environment.",
            ]),
            ("EDUCATION", [
                "Bachelor of Computer Networks | Fictional North Engineering University | 2020 - 2024 | GPA: 3.1/4.0",
            ]),
        ],
    },
]


def pdf_text(value):
    return value.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)')


def render_pdf(cv):
    """Create an A4 PDF with selectable text and embedded standard-font references."""
    pages = []
    commands = []
    y = 792

    def line(text, size=10, bold=False, color='0.16 0.20 0.26'):
        nonlocal y, commands
        if y < 55:
            pages.append('\n'.join(commands))
            commands = []
            y = 792
        font = 'F2' if bold else 'F1'
        commands.append(
            f'BT /{font} {size} Tf {color} rg 1 0 0 1 48 {y} Tm ({pdf_text(text)}) Tj ET'
        )
        y -= size + 5

    line(cv['name'], 23, True, '0.10 0.25 0.40')
    line(cv['role'], 13, True)
    line(cv['email'] + ' | ' + cv['location'], 9)
    line('SYNTHETIC DEMO CV - All names, employers and education details are fictional.', 8)
    y -= 9
    for title, paragraphs in cv['sections']:
        # Keep the section heading with the start of its first paragraph.
        if y < 110:
            pages.append('\n'.join(commands))
            commands = []
            y = 792
        line(title, 11, True, '0.10 0.25 0.40')
        for paragraph in paragraphs:
            for wrapped in textwrap.wrap(paragraph, width=96):
                line(wrapped)
            y -= 4
        y -= 7
    if commands:
        pages.append('\n'.join(commands))

    objects = [b'', b'',
               b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',
               b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>']
    page_ids = []
    for content in pages:
        page_id = len(objects) + 1
        stream_id = page_id + 1
        page_ids.append(page_id)
        objects.append((
            f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] '
            f'/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> '
            f'/Contents {stream_id} 0 R >>'
        ).encode('ascii'))
        stream = content.encode('ascii')
        objects.append(f'<< /Length {len(stream)} >>\nstream\n'.encode('ascii') + stream + b'\nendstream')
    objects[0] = b'<< /Type /Catalog /Pages 2 0 R >>'
    kids = ' '.join(f'{page_id} 0 R' for page_id in page_ids)
    objects[1] = f'<< /Type /Pages /Kids [{kids}] /Count {len(page_ids)} >>'.encode('ascii')
    output = bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n')
    offsets = [0]
    for index, obj in enumerate(objects, start=1):
        offsets.append(len(output))
        output.extend(f'{index} 0 obj\n'.encode('ascii') + obj + b'\nendobj\n')
    xref = len(output)
    output.extend(f'xref\n0 {len(objects) + 1}\n0000000000 65535 f \n'.encode('ascii'))
    for offset in offsets[1:]:
        output.extend(f'{offset:010d} 00000 n \n'.encode('ascii'))
    output.extend((f'trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n'
                   f'startxref\n{xref}\n%%EOF\n').encode('ascii'))
    return bytes(output)


def main():
    output_dir = Path(__file__).resolve().parent / 'cv_pdfs'
    output_dir.mkdir(parents=True, exist_ok=True)
    targets = [output_dir / cv['file'] for cv in CVS]
    existing = [path.name for path in targets if path.exists()]
    if existing:
        raise SystemExit('No files were written. Refusing to overwrite existing PDFs: ' + ', '.join(existing))
    for cv, path in zip(CVS, targets):
        data = render_pdf(cv)
        path.write_bytes(data)
        print(f'Created: {path} ({len(data)} bytes)')
    print('Done: 5 synthetic demo CVs. AI extraction results and match scores are not guaranteed.')


if __name__ == '__main__':
    main()
