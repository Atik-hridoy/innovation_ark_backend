from django.db import migrations


DEFAULT_SERVICES = [
    {
        'slug': 'web-development',
        'title': 'Web Development',
        'short_title': 'Web platform',
        'client_need': '“We need a browser-based system for customers or staff.”',
        'one_liner': 'Web platforms for customers and business operations—built around your daily workflows.',
        'explore_label': 'Explore web development',
        'hero_intro': 'Web platforms for customers and business operations.',
        'what_we_build': [
            'Customer portals',
            'Internal dashboards',
            'Booking systems',
            'E-commerce & order portals',
        ],
        'possible_scope': [
            'User accounts & login',
            'Role-based access permissions',
            'Search & filtering',
            'Reporting & exports',
            'Third-party integrations',
        ],
        'first_release_heading': 'Example first release scope',
        'first_release_body': 'A possible first release: product records, stock updates, order entry, and basic reporting. Additional workflows and integrations are scoped around your requirements.',
        'deliverables': [
            'Agreed interface designs',
            'Developed web application',
            'Testing & quality review',
            'Deployment & team handover',
        ],
        'process_steps': ['Requirements', 'Scope', 'Design', 'Development', 'Review', 'Release'],
        'faqs': [
            {'question': 'Do we need our own hosting before starting?', 'answer': 'No. We can recommend a suitable hosting setup or deploy to your existing cloud account during the release phase.'},
            {'question': 'Can it connect with our existing spreadsheets or systems?', 'answer': 'Yes. During scoping we review your existing tools, CSV/Excel workflows, or APIs and plan what should be imported or connected.'},
            {'question': 'Who provides the content and product data?', 'answer': 'You provide your business copy, pricing, and product records; we structure the interface so your team can update them easily after handover.'},
        ],
        'cta_label': 'Discuss your web project',
        'contact_option': 'Web platform',
        'has_automation_demo': False,
        'sort_order': 1,
        'is_published': True,
    },
    {
        'slug': 'mobile-app-development',
        'title': 'Mobile App Development',
        'short_title': 'Mobile app',
        'client_need': '“We want customers to use our service directly from their phones.”',
        'one_liner': 'Cross-platform Android and iOS apps connected cleanly to your admin dashboard.',
        'explore_label': 'Explore mobile development',
        'hero_intro': 'Mobile apps that put your service in your customers’ hands on Android and iOS.',
        'what_we_build': [
            'Customer & student companion apps',
            'Booking & service tracking apps',
            'Field-staff & delivery apps',
            'Admin portals to manage app content',
        ],
        'possible_scope': [
            'Android & iOS app builds',
            'Push notifications & reminders',
            'Offline-friendly data caching',
            'Admin dashboard for content updates',
            'Secure user authentication',
        ],
        'first_release_heading': 'Example first release scope (e.g. Training Centre App)',
        'first_release_body': 'A possible first release: student login, class schedule, lesson materials uploaded by admins, and announcements. Live quizzes or payment gateways can be scoped in a later phase.',
        'deliverables': [
            'Clickable screen flows & UI design',
            'Android / iOS application build',
            'Connected admin backend & APIs',
            'Store submission support & handover',
        ],
        'process_steps': ['Requirements', 'Scope', 'Design', 'Development', 'Review', 'Release'],
        'faqs': [
            {'question': 'What will students or customers actually do in the app?', 'answer': 'We map the core daily actions first—such as viewing schedules, accessing materials, placing orders, or receiving updates—so the app stays fast and clear.'},
            {'question': 'How does our admin team update content in the app?', 'answer': 'Every mobile app is paired with a web admin panel where your staff can publish updates, upload files, or manage users without touching code.'},
            {'question': 'Do we have to launch on both Android and iOS at once?', 'answer': 'Not necessarily. We build with cross-platform Flutter so both are supported, and you can choose to launch Android first or both together based on your audience.'},
        ],
        'cta_label': 'Discuss your mobile app',
        'contact_option': 'Mobile app',
        'has_automation_demo': False,
        'sort_order': 2,
        'is_published': True,
    },
    {
        'slug': 'ai-automation',
        'title': 'AI & Automation',
        'short_title': 'Automation',
        'client_need': '“We keep copying, checking, or processing the same information manually.”',
        'one_liner': 'Practical workflow automation that extracts, checks, and routes data with human review.',
        'explore_label': 'Explore AI & automation',
        'hero_intro': 'Practical automation for repetitive document entry, checks, and internal handoffs.',
        'what_we_build': [
            'Invoice & document data extraction',
            'Automated enquiry routing & summaries',
            'Spreadsheet & ERP sync pipelines',
            'Human-in-the-loop review queues',
        ],
        'possible_scope': [
            'Structured field extraction',
            'Validation & duplicate checks',
            'Editable review screen before export',
            'CSV / Excel / API export',
            'Activity logs for auditability',
        ],
        'first_release_heading': 'Example first release scope (e.g. Accounts Invoice Workflow)',
        'first_release_body': 'A possible first release: upload or forward sample invoices, extract supplier, invoice number, and total into an editable review table, and export approved rows to CSV/Excel.',
        'deliverables': [
            'Workflow mapping & input/output spec',
            'Extraction & validation pipeline',
            'Human review interface',
            'Deployment & team walkthrough',
        ],
        'process_steps': ['Requirements', 'Scope', 'Prototype', 'Development', 'Review', 'Release'],
        'faqs': [
            {'question': 'What inputs can the automation read?', 'answer': 'PDFs, scanned invoices, form submissions, emails, or structured spreadsheets—scoped around the exact formats your team receives.'},
            {'question': 'What if the extracted data has a mistake?', 'answer': 'We design a human review step before anything is exported or saved to your accounting sheet, so your team stays in control.'},
            {'question': 'Do we need a large AI budget to start?', 'answer': 'No. We start with one repetitive bottleneck, validate accuracy on your real sample documents, and only expand what proves useful.'},
        ],
        'cta_label': 'Discuss your automation workflow',
        'contact_option': 'Automation',
        'has_automation_demo': True,
        'sort_order': 3,
        'is_published': True,
    },
    {
        'slug': 'cloud-infrastructure',
        'title': 'Cloud Infrastructure',
        'short_title': 'Cloud support',
        'client_need': '“We already have software; we need deployment, hosting, and monitoring organized.”',
        'one_liner': 'Reliable server setup, automated backups, SSL, and ongoing monitoring for live applications.',
        'explore_label': 'Explore cloud infrastructure',
        'hero_intro': 'Organized deployment, hosting, backups, and monitoring for your live software.',
        'what_we_build': [
            'VPS & cloud server provisioning',
            'Zero-downtime deployment pipelines',
            'SSL, domain & reverse-proxy setup',
            'Automated database & media backups',
        ],
        'possible_scope': [
            'Server hardening & firewall rules',
            'Automated backup schedules',
            'Uptime & error monitoring alerts',
            'Database migration & tuning',
            'Ongoing maintenance retainer',
        ],
        'first_release_heading': 'Example first release scope',
        'first_release_body': 'A possible first release: audit your existing server, configure clean Nginx/SSL routing, set up automated daily database backups, and add uptime alerts.',
        'deliverables': [
            'Configured production environment',
            'Automated backup & restore verification',
            'Monitoring & alert setup',
            'Runbook & access handover',
        ],
        'process_steps': ['Audit', 'Scope', 'Provision', 'Migrate', 'Verify', 'Handover'],
        'faqs': [
            {'question': 'Which parts of hosting and support are included?', 'answer': 'We clearly separate one-time setup (server, SSL, deployment, backups) from optional ongoing monthly monitoring and maintenance.'},
            {'question': 'Can you work with our existing VPS or AWS account?', 'answer': 'Yes. We deploy directly onto your OVH, DigitalOcean, Hostinger, or AWS account so you retain full ownership.'},
            {'question': 'Will our live site go down during migration?', 'answer': 'We stage and verify the new environment first, then switch DNS/routing during a planned low-traffic window.'},
        ],
        'cta_label': 'Discuss your infrastructure',
        'contact_option': 'Cloud support',
        'has_automation_demo': False,
        'sort_order': 4,
        'is_published': True,
    },
]


def seed_services(apps, schema_editor):
    Service = apps.get_model('projects', 'Service')
    for svc in DEFAULT_SERVICES:
        Service.objects.get_or_create(slug=svc['slug'], defaults=svc)


def reverse_seed_services(apps, schema_editor):
    Service = apps.get_model('projects', 'Service')
    Service.objects.filter(slug__in=[s['slug'] for s in DEFAULT_SERVICES]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('projects', '0008_service_contactmessage_budget_range_and_more'),
    ]

    operations = [
        migrations.RunPython(seed_services, reverse_seed_services),
    ]

