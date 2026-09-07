{
    'name': 'Training Center',
    'version': '1.0',
    'category': 'Education',
    'summary': 'Training center management system',
    'author': 'Your Name',
    'license': 'LGPL-3',
    'description': """
        Manage students, trainers, courses and enrollments.
    """,
    'depends': ['base','web'],
    'data': [
        'security/ir.model.access.csv',
        'views/student_views.xml',
        'views/trainer_views.xml',
        'views/course_views.xml',
        'views/enrollment_views.xml',
        'views/session_views.xml',
        'data/demo_data.xml',
    ],
    'installable': True,
    'application': True,
}