from datetime import date, time, timedelta
from django.core.management.base import BaseCommand
from workshops.models import Workshop

class Command(BaseCommand):
    help = 'Populate NEXUS with 50 realistic demonstration workshops.'

    def handle(self, *args, **options):
        topics = ['Applied Generative AI', 'Research Data Storytelling', 'Cybersecurity Threat Modelling', 'Building REST APIs with Django', 'Cloud-Native Deployment', 'Machine Learning Evaluation', 'Open Source Contribution', 'Academic Writing & Reproducibility', 'SQL Performance Clinic', 'Computer Vision Applications', 'Responsible AI', 'Data Engineering Pipelines', 'MLOps in Practice', 'Advanced Python', 'Natural Language Processing', 'Graph Analytics', 'IoT Systems', 'UX for Research Tools', 'Big Data Architectures', 'Privacy Engineering', 'Scientific Visualization']
        speakers = ['Dr. Ananya Rao', 'Prof. Karthik Menon', 'Ms. Nisha Thomas', 'Mr. Arjun Nair', 'Dr. Meera Joseph', 'Prof. Rahul Iyer', 'Ms. Divya Kumar', 'Dr. Sanjay Paul', 'Dr. Kavya Shetty', 'Prof. Vivek Sharma']
        venues = ['Innovation Lab · Block B', 'Data Science Studio', 'Seminar Hall 1', 'Web Technologies Lab', 'Computer Lab 3', 'Research Lab 2', 'Collaboration Hub', 'Conference Room A', 'Auditorium · Level 2', 'Learning Commons']
        categories = ['AI', 'Data Science', 'Cybersecurity', 'Web Development', 'Cloud Computing', 'Machine Learning', 'Research Skills', 'Open Source', 'Databases', 'Computer Vision']
        descriptions = ['Explore foundational concepts and practice with guided, hands-on exercises.', 'Learn contemporary tools, workflows and methods through collaborative activities.', 'Build practical skills and apply research-oriented techniques to real scenarios.', 'Discuss emerging challenges, evaluate approaches and develop a prototype.']
        kinds = ['Hands-on Workshop', 'Research Colloquium', 'Technical Seminar', 'Practical Lab', 'Innovation Session']
        # Remove the earlier malformed placeholder record created by the broken version.
        Workshop.objects.filter(title__contains='{topics').delete()
        created = 0
        base = date.today() + timedelta(days=7)
        for i in range(50):
            title = f'{topics[i % len(topics)]} — {kinds[i % len(kinds)]} {i+1:02d}'
            data = dict(title=title, speaker_name=speakers[i % len(speakers)],
                speaker_email=f'speaker{i % len(speakers)}@example.edu',
                session_date=base + timedelta(days=i*2), start_time=time(9 + (i % 7), 0),
                end_time=time(10 + (i % 7), 30), venue=venues[i % len(venues)],
                seat_limit=25 + (i % 6)*10, category=categories[i % len(categories)],
                description=descriptions[i % len(descriptions)])
            _, was_created = Workshop.objects.get_or_create(title=title, defaults=data)
            created += int(was_created)
        total = Workshop.objects.filter(session_date__gte=date.today()).count()
        self.stdout.write(self.style.SUCCESS(f'Added {created} new sample workshops; {total} upcoming workshops are available.'))
