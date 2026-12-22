EXTRA_LEARN_HUB_COURSES = [
    {
        "course": {
            "slug": "c-basics",
            "title": "C Basics for Placements",
            "description": "Learn C fundamentals, variables, loops, functions, arrays, and pointers for placement preparation.",
            "category": "Programming",
            "level": "Beginner",
            "estimated_hours": 10,
            "is_published": True,
        },
        "lessons": [
            {
                "slug": "c-introduction",
                "title": "Introduction to C",
                "summary": "Understand C language basics, compilation flow, and first program.",
                "order_index": 1,
                "estimated_minutes": 35,
                "content_json": {
                    "intro": "C is a foundational programming language used to build problem-solving skills and understand low-level concepts.",
                    "sections": [
                        {
                            "type": "explanation",
                            "title": "Why C?",
                            "content": "C teaches memory, syntax discipline, and problem solving."
                        },
                        {
                            "type": "example",
                            "title": "Hello World",
                            "code": '#include <stdio.h>\\nint main(){ printf("Hello World"); return 0; }',
                            "explanation": "Basic C program structure."
                        },
                    ],
                },
                "exercises": [
                    {
                        "exercise_type": "mcq",
                        "prompt": "Which function is the entry point of a C program?",
                        "choices_json": ["start()", "main()", "run()", "init()"],
                        "answer_json": "main()",
                        "explanation": "Execution of a C program starts from main().",
                        "difficulty": "easy",
                    }
                ],
            }
        ],
    },

    {
        "course": {
            "slug": "cpp-basics",
            "title": "C++ Basics + STL",
            "description": "Build strong C++ basics for DSA and interviews, including OOP intro and STL overview.",
            "category": "Programming",
            "level": "Beginner",
            "estimated_hours": 12,
            "is_published": True,
        },
        "lessons": [
            {
                "slug": "cpp-syntax-iostream",
                "title": "C++ Syntax and I/O",
                "summary": "Learn basic C++ syntax, cin/cout, and variables.",
                "order_index": 1,
                "estimated_minutes": 35,
                "content_json": {
                    "intro": "C++ is one of the most important languages for placement coding rounds.",
                    "sections": [
                        {
                            "type": "explanation",
                            "title": "cin and cout",
                            "content": "cin is used for input and cout for output."
                        },
                        {
                            "type": "example",
                            "title": "Simple I/O",
                            "code": '#include <iostream>\\nusing namespace std;\\nint main(){ int x; cin>>x; cout<<x; }',
                            "explanation": "Basic input-output in C++."
                        },
                    ],
                },
                "exercises": [
                    {
                        "exercise_type": "mcq",
                        "prompt": "Which header is commonly used for basic input/output in C++?",
                        "choices_json": ["<stdio.h>", "<iostream>", "<string>", "<math.h>"],
                        "answer_json": "<iostream>",
                        "explanation": "iostream provides cin and cout.",
                        "difficulty": "easy",
                    }
                ],
            }
        ],
    },

    {
        "course": {
            "slug": "dsa-arrays",
            "title": "DSA Arrays & Two Pointers",
            "description": "Master arrays, prefix sums, two pointers, and common coding interview patterns.",
            "category": "DSA",
            "level": "Beginner",
            "estimated_hours": 14,
            "is_published": True,
        },
        "lessons": [
            {
                "slug": "arrays-intro",
                "title": "Introduction to Arrays",
                "summary": "Learn array basics, traversal, insertion, deletion, and common operations.",
                "order_index": 1,
                "estimated_minutes": 40,
                "content_json": {
                    "intro": "Arrays are the first major DSA topic for placements.",
                    "sections": [
                        {
                            "type": "explanation",
                            "title": "What is an Array?",
                            "content": "An array stores elements in contiguous memory locations."
                        },
                        {
                            "type": "example",
                            "title": "Traversal",
                            "code": "for(int i=0;i<n;i++) cout<<arr[i];",
                            "explanation": "Simple array traversal."
                        },
                    ],
                },
                "exercises": [
                    {
                        "exercise_type": "mcq",
                        "prompt": "Which data structure stores elements in contiguous memory?",
                        "choices_json": ["Linked List", "Array", "Graph", "Tree"],
                        "answer_json": "Array",
                        "explanation": "Array elements are stored in contiguous memory.",
                        "difficulty": "easy",
                    }
                ],
            }
        ],
    },

    {
        "course": {
            "slug": "oops",
            "title": "OOPs for Interviews",
            "description": "Learn classes, objects, inheritance, encapsulation, abstraction, and polymorphism.",
            "category": "Core CS",
            "level": "Beginner",
            "estimated_hours": 9,
            "is_published": True,
        },
        "lessons": [
            {
                "slug": "oops-pillars",
                "title": "The 4 Pillars of OOP",
                "summary": "Understand encapsulation, inheritance, polymorphism, and abstraction.",
                "order_index": 1,
                "estimated_minutes": 45,
                "content_json": {
                    "intro": "OOP is one of the most frequently asked interview topics.",
                    "sections": [
                        {
                            "type": "explanation",
                            "title": "Encapsulation",
                            "content": "Wrapping data and methods into a single unit."
                        },
                        {
                            "type": "explanation",
                            "title": "Inheritance",
                            "content": "Creating a new class from an existing class."
                        },
                    ],
                },
                "exercises": [
                    {
                        "exercise_type": "mcq",
                        "prompt": "Which OOP concept is used to hide implementation details?",
                        "choices_json": ["Inheritance", "Abstraction", "Overloading", "Constructor"],
                        "answer_json": "Abstraction",
                        "explanation": "Abstraction hides unnecessary implementation details.",
                        "difficulty": "easy",
                    }
                ],
            }
        ],
    },

    {
        "course": {
            "slug": "dbms",
            "title": "DBMS for Placements",
            "description": "Understand DBMS basics, keys, normalization, transactions, and interview questions.",
            "category": "Core CS",
            "level": "Beginner",
            "estimated_hours": 10,
            "is_published": True,
        },
        "lessons": [
            {
                "slug": "dbms-intro",
                "title": "Introduction to DBMS",
                "summary": "Learn what DBMS is, why it is used, and common database terms.",
                "order_index": 1,
                "estimated_minutes": 40,
                "content_json": {
                    "intro": "DBMS is heavily asked in technical interviews and useful in projects.",
                    "sections": [
                        {
                            "type": "explanation",
                            "title": "DBMS",
                            "content": "A DBMS is software used to create, manage, and retrieve data efficiently."
                        },
                        {
                            "type": "explanation",
                            "title": "Primary Key",
                            "content": "A primary key uniquely identifies each row in a table."
                        },
                    ],
                },
                "exercises": [
                    {
                        "exercise_type": "mcq",
                        "prompt": "What is the main purpose of a primary key?",
                        "choices_json": [
                            "Store images",
                            "Uniquely identify rows",
                            "Sort data",
                            "Create joins automatically"
                        ],
                        "answer_json": "Uniquely identify rows",
                        "explanation": "A primary key uniquely identifies a record in a table.",
                        "difficulty": "easy",
                    }
                ],
            }
        ],
    },

    {
        "course": {
            "slug": "operating-systems",
            "title": "Operating Systems Essentials",
            "description": "Learn processes, threads, scheduling, deadlocks, and memory management for interviews.",
            "category": "Core CS",
            "level": "Intermediate",
            "estimated_hours": 11,
            "is_published": True,
        },
        "lessons": [
            {
                "slug": "os-process-thread",
                "title": "Processes vs Threads",
                "summary": "Understand the difference between processes and threads.",
                "order_index": 1,
                "estimated_minutes": 45,
                "content_json": {
                    "intro": "OS concepts are common in technical interviews.",
                    "sections": [
                        {
                            "type": "explanation",
                            "title": "Process",
                            "content": "A process is a program in execution with its own memory space."
                        },
                        {
                            "type": "explanation",
                            "title": "Thread",
                            "content": "A thread is a lightweight unit of execution inside a process."
                        },
                    ],
                },
                "exercises": [
                    {
                        "exercise_type": "mcq",
                        "prompt": "Threads of the same process usually share:",
                        "choices_json": ["Nothing", "Code and heap memory", "Different CPUs only", "Different OS kernels"],
                        "answer_json": "Code and heap memory",
                        "explanation": "Threads within a process share many resources like code and heap.",
                        "difficulty": "easy",
                    }
                ],
            }
        ],
    },

    {
        "course": {
            "slug": "aptitude-basics",
            "title": "Placement Aptitude Basics",
            "description": "Prepare percentages, ratios, averages, speed-distance-time, and logical reasoning for placement tests.",
            "category": "Aptitude",
            "level": "Beginner",
            "estimated_hours": 12,
            "is_published": True,
        },
        "lessons": [
            {
                "slug": "percentages-basics",
                "title": "Percentages Basics",
                "summary": "Learn how to solve percentage questions quickly for placement tests.",
                "order_index": 1,
                "estimated_minutes": 35,
                "content_json": {
                    "intro": "Percentages are one of the most common aptitude topics.",
                    "sections": [
                        {
                            "type": "explanation",
                            "title": "Percentage Formula",
                            "content": "Percentage = (part / whole) * 100"
                        },
                        {
                            "type": "example",
                            "title": "Example",
                            "content": "What is 20% of 150? Answer = 30"
                        },
                    ],
                },
                "exercises": [
                    {
                        "exercise_type": "mcq",
                        "prompt": "25% of 200 is:",
                        "choices_json": ["25", "40", "50", "75"],
                        "answer_json": "50",
                        "explanation": "25% of 200 = 50.",
                        "difficulty": "easy",
                    }
                ],
            }
        ],
    },
]