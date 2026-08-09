{
    'name': 'Training Center',
    'version': '1.0',
    'category': 'Education',
    'summary': 'Training center management',
    'description': """
        Manage students, trainers, courses and enrollments.
    """,
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/student_views.xml',
        'views/trainer_views.xml',
        'views/course_views.xml',
        'views/enrollment_views.xml',
    ],
    'installable': True,
    'application': True,
}