
# ==========================================
# CAMPUSCART - SMART SEMESTER KIT DATA
# ==========================================

BRANCHES = {
    "CSE": "Computer Science & Engineering",
    "CSE_AI_ML": "CSE - Artificial Intelligence & ML",
    "IT": "Information Technology",
    "ECE": "Electronics & Communication Engineering"
}


# Each item:
# (item name, category, recommendation reason)

COMMON_KITS = {

    1: [
        (
            "Engineering Mathematics - I",
            "Books",
            "Useful for first-year mathematics concepts."
        ),
        (
            "Engineering Physics / Chemistry Reference",
            "Books",
            "Choose according to your semester syllabus."
        ),
        (
            "Scientific Calculator",
            "Electronics",
            "Helpful for numerical calculations."
        ),
        (
            "Practical Record Notebook",
            "Stationery",
            "For laboratory observations and records."
        ),
        (
            "Stationery Starter Pack",
            "Stationery",
            "Notebooks, pens, highlighters and files."
        )
    ],

    2: [
        (
            "Engineering Mathematics - II",
            "Books",
            "For second-semester mathematical concepts."
        ),
        (
            "Programming Fundamentals Book",
            "Books",
            "Useful for introductory programming practice."
        ),
        (
            "Scientific Calculator",
            "Electronics",
            "For mathematical and numerical problems."
        ),
        (
            "Programming Practical Notebook",
            "Stationery",
            "Maintain programming and lab records."
        ),
        (
            "USB Drive",
            "Electronics",
            "Useful for storing academic files."
        )
    ]

}


# ==========================================
# COMPUTER SCIENCE KIT
# ==========================================

CSE_KITS = {

    3: [
        ("Data Structures & Algorithms", "Books",
         "For learning arrays, trees, stacks and sorting."),
        ("Discrete Mathematics", "Books",
         "For mathematical foundations of computer science."),
        ("DBMS Practical Manual", "Lab Essentials",
         "For SQL and database laboratory work."),
        ("Coding Notebook", "Stationery",
         "For algorithms and programming notes."),
        ("USB Drive", "Electronics",
         "For academic files and practical submissions.")
    ],

    4: [
        ("Operating Systems", "Books",
         "For process, memory and resource management."),
        ("Computer Networks", "Books",
         "For networking concepts and protocols."),
        ("Python Programming Reference", "Books",
         "For practical coding and application development."),
        ("Lab Record Notebook", "Stationery",
         "For maintaining laboratory records."),
        ("Wireless Headphones", "Electronics",
         "Useful for online lectures and learning.")
    ],

    5: [
        ("Software Engineering", "Books",
         "For software development methodologies."),
        ("Machine Learning Fundamentals", "Books",
         "For introductory AI and ML concepts."),
        ("Cloud Computing Reference", "Books",
         "For cloud services and architecture."),
        ("Project Documentation Notebook", "Stationery",
         "For project planning and documentation.")
    ],

    6: [
        ("Deep Learning Fundamentals", "Books",
         "For neural networks and deep learning."),
        ("Data Analytics Reference", "Books",
         "For data analysis and visualization."),
        ("Database Systems Reference", "Books",
         "For advanced database concepts."),
        ("External Storage", "Electronics",
         "For project datasets and development files.")
    ],

    7: [
        ("System Design Reference", "Books",
         "For scalable application architecture."),
        ("Cybersecurity Handbook", "Books",
         "For application and network security."),
        ("Cloud Development Essentials", "Books",
         "For cloud deployment and development."),
        ("Project Lab Record", "Lab Essentials",
         "For final-year project documentation.")
    ],

    8: [
        ("Final Year Project Documentation Kit", "Stationery",
         "For project reports and documentation."),
        ("Software Deployment Reference", "Books",
         "For application deployment concepts."),
        ("Technical Interview Preparation", "Books",
         "For placement and technical preparation."),
        ("External Storage", "Electronics",
         "For project backup and submission files.")
    ]

}


# ==========================================
# CSE ARTIFICIAL INTELLIGENCE & ML KIT
# ==========================================

AI_ML_KITS = {

    3: [
        ("Python Programming", "Books",
         "For Python programming and problem solving."),
        ("Probability & Statistics", "Books",
         "For mathematical foundations of AI."),
        ("Data Structures", "Books",
         "For efficient data organization."),
        ("Scientific Calculator", "Electronics",
         "For mathematical calculations."),
        ("Programming Lab Notebook", "Stationery",
         "For coding and practical records.")
    ],

    4: [
        ("Machine Learning", "Books",
         "For supervised and unsupervised learning."),
        ("Database Management Systems", "Books",
         "For SQL and database concepts."),
        ("Linear Algebra Reference", "Books",
         "For mathematical foundations of ML."),
        ("Python Practical Record", "Lab Essentials",
         "For machine learning experiments."),
        ("USB Drive", "Electronics",
         "For datasets and project files.")
    ],

    5: [
        ("Deep Learning", "Books",
         "For neural networks and deep learning models."),
        ("Data Visualization", "Books",
         "For understanding and presenting datasets."),
        ("Artificial Intelligence Reference", "Books",
         "For AI concepts and algorithms."),
        ("Project Notebook", "Stationery",
         "For experiments and project documentation.")
    ],

    6: [
        ("Natural Language Processing", "Books",
         "For language-based AI applications."),
        ("Computer Vision", "Books",
         "For image processing and visual AI."),
        ("Data Science Handbook", "Books",
         "For analytical concepts and techniques."),
        ("External Storage", "Electronics",
         "For datasets and model files.")
    ],

    7: [
        ("MLOps Reference", "Books",
         "For machine learning deployment workflows."),
        ("Cloud AI Services Guide", "Books",
         "For cloud-based AI applications."),
        ("System Design Reference", "Books",
         "For designing scalable AI applications."),
        ("AI Project Documentation Kit", "Lab Essentials",
         "For capstone and project records.")
    ],

    8: [
        ("Final Year AI Project Kit", "Lab Essentials",
         "For final-year AI project experiments."),
        ("Research Paper Documentation", "Stationery",
         "For research and project reporting."),
        ("AI Deployment Reference", "Books",
         "For deploying machine learning applications."),
        ("External Storage", "Electronics",
         "For model backups and project datasets.")
    ]

}


# ==========================================
# INFORMATION TECHNOLOGY KIT
# ==========================================

IT_KITS = {

    3: [
        ("Data Structures", "Books",
         "For algorithms and programming foundations."),
        ("Database Management Systems", "Books",
         "For relational databases and SQL."),
        ("Computer Networks", "Books",
         "For networking fundamentals."),
        ("Programming Lab Notebook", "Stationery",
         "For practical records."),
        ("USB Drive", "Electronics",
         "For academic file storage.")
    ],

    4: [
        ("Operating Systems", "Books",
         "For operating system fundamentals."),
        ("Web Development", "Books",
         "For frontend and backend development."),
        ("Software Engineering", "Books",
         "For software engineering practices."),
        ("Lab Record Notebook", "Lab Essentials",
         "For practical assignments.")
    ],

    5: [
        ("Cloud Computing", "Books",
         "For cloud infrastructure concepts."),
        ("Cybersecurity Fundamentals", "Books",
         "For security and threat concepts."),
        ("Database Systems", "Books",
         "For database design."),
        ("Project Notebook", "Stationery",
         "For technical project documentation.")
    ],

    6: [
        ("System Design", "Books",
         "For scalable software architecture."),
        ("Data Analytics", "Books",
         "For analytical techniques."),
        ("Network Security", "Books",
         "For secure network architecture."),
        ("External Storage", "Electronics",
         "For development projects.")
    ],

    7: [
        ("Advanced Web Technologies", "Books",
         "For modern application development."),
        ("Cloud Security", "Books",
         "For securing cloud infrastructure."),
        ("Project Management", "Books",
         "For project planning."),
        ("Project Record", "Lab Essentials",
         "For final-year documentation.")
    ],

    8: [
        ("Final Year Project Kit", "Lab Essentials",
         "For capstone project work."),
        ("Technical Interview Guide", "Books",
         "For technical placement preparation."),
        ("Software Deployment Guide", "Books",
         "For application deployment."),
        ("External Storage", "Electronics",
         "For project backup.")
    ]

}


# ==========================================
# ELECTRONICS & COMMUNICATION KIT
# ==========================================

ECE_KITS = {

    3: [
        ("Electronic Devices", "Books",
         "For semiconductor and electronic concepts."),
        ("Digital Electronics", "Books",
         "For digital logic and circuits."),
        ("Circuit Theory Reference", "Books",
         "For circuit analysis."),
        ("Scientific Calculator", "Electronics",
         "For engineering calculations."),
        ("Electronics Lab Notebook", "Lab Essentials",
         "For laboratory observations.")
    ],

    4: [
        ("Analog Electronics", "Books",
         "For amplifier and analog circuit concepts."),
        ("Signals & Systems", "Books",
         "For signal processing fundamentals."),
        ("Microprocessor Reference", "Books",
         "For processor architecture."),
        ("Breadboard Experiment Kit", "Lab Essentials",
         "For circuit experiments.")
    ],

    5: [
        ("Digital Communication", "Books",
         "For communication system concepts."),
        ("Microcontrollers", "Books",
         "For embedded programming."),
        ("Control Systems", "Books",
         "For control system concepts."),
        ("Electronics Practical Record", "Stationery",
         "For lab documentation.")
    ],

    6: [
        ("Digital Signal Processing", "Books",
         "For signal processing techniques."),
        ("Embedded Systems", "Books",
         "For embedded application development."),
        ("Wireless Communication", "Books",
         "For wireless technologies."),
        ("Electronics Lab Kit", "Lab Essentials",
         "For practical circuit development.")
    ],

    7: [
        ("VLSI Design", "Books",
         "For integrated circuit design concepts."),
        ("IoT Systems", "Books",
         "For connected device applications."),
        ("Communication Networks", "Books",
         "For network architecture."),
        ("Project Record", "Lab Essentials",
         "For project documentation.")
    ],

    8: [
        ("Final Year ECE Project Kit", "Lab Essentials",
         "For final-year hardware project work."),
        ("Technical Interview Guide", "Books",
         "For placement preparation."),
        ("Embedded Project Reference", "Books",
         "For project development."),
        ("External Storage", "Electronics",
         "For project backups.")
    ]

}


def get_semester_kit(branch, semester):

    if branch not in BRANCHES:
        return []

    if semester not in range(1, 9):
        return []

    # Common first-year recommendations
    if semester in COMMON_KITS:
        raw_items = COMMON_KITS[semester]

    else:

        kit_mapping = {
            "CSE": CSE_KITS,
            "CSE_AI_ML": AI_ML_KITS,
            "IT": IT_KITS,
            "ECE": ECE_KITS
        }

        raw_items = kit_mapping[branch].get(semester, [])

    return [
        {
            "name": name,
            "category": category,
            "reason": reason
        }
        for name, category, reason in raw_items
    ]
