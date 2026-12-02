"""
Utility module for providing curated YouTube video tutorials and interactive Mock Test questions for Career Roadmap topics.
"""

YOUTUBE_RESOURCES = {
    "python": [
        {
            "title": "Python Tutorial for Beginners - Full Course",
            "url": "https://www.youtube.com/watch?v=_uQrJ0TkZlc",
            "channel": "Programming with Mosh",
            "duration": "6h 14m",
            "thumbnail": "https://img.youtube.com/vi/_uQrJ0TkZlc/hqdefault.jpg"
        },
        {
            "title": "Python for Beginners - Learn Python in 1 Hour",
            "url": "https://www.youtube.com/watch?v=kqtD5dpn9C8",
            "channel": "Programming with Mosh",
            "duration": "1h 00m",
            "thumbnail": "https://img.youtube.com/vi/kqtD5dpn9C8/hqdefault.jpg"
        },
        {
            "title": "Python Full Course - FreeCodeCamp",
            "url": "https://www.youtube.com/watch?v=rfscVS0vtbw",
            "channel": "freeCodeCamp.org",
            "duration": "4h 26m",
            "thumbnail": "https://img.youtube.com/vi/rfscVS0vtbw/hqdefault.jpg"
        }
    ],
    "fastapi": [
        {
            "title": "FastAPI Course - Build Modern Python APIs",
            "url": "https://www.youtube.com/watch?v=VSQZl43GgPR",
            "channel": "freeCodeCamp.org",
            "duration": "2h 30m",
            "thumbnail": "https://img.youtube.com/vi/VSQZl43GgPR/hqdefault.jpg"
        },
        {
            "title": "FastAPI in 100 Seconds",
            "url": "https://www.youtube.com/watch?v=0sOvCWFmrtA",
            "channel": "Fireship",
            "duration": "2m 15m",
            "thumbnail": "https://img.youtube.com/vi/0sOvCWFmrtA/hqdefault.jpg"
        }
    ],
    "react": [
        {
            "title": "React JS Full Course 2024",
            "url": "https://www.youtube.com/watch?v=bMknfKXIFA8",
            "channel": "freeCodeCamp.org",
            "duration": "12h 00m",
            "thumbnail": "https://img.youtube.com/vi/bMknfKXIFA8/hqdefault.jpg"
        },
        {
            "title": "React in 100 Seconds",
            "url": "https://www.youtube.com/watch?v=Tn6-PIqc4UM",
            "channel": "Fireship",
            "duration": "2m 20m",
            "thumbnail": "https://img.youtube.com/vi/Tn6-PIqc4UM/hqdefault.jpg"
        }
    ],
    "machine learning": [
        {
            "title": "Machine Learning Course for Beginners",
            "url": "https://www.youtube.com/watch?v=i_LwzRVP7bg",
            "channel": "freeCodeCamp.org",
            "duration": "9h 52m",
            "thumbnail": "https://img.youtube.com/vi/i_LwzRVP7bg/hqdefault.jpg"
        },
        {
            "title": "StatQuest: Machine Learning Fundamentals",
            "url": "https://www.youtube.com/watch?v=Gv9_4yMHFhI",
            "channel": "StatQuest with Josh Starmer",
            "duration": "15m",
            "thumbnail": "https://img.youtube.com/vi/Gv9_4yMHFhI/hqdefault.jpg"
        }
    ],
    "deep learning": [
        {
            "title": "PyTorch for Deep Learning & Machine Learning Full Course",
            "url": "https://www.youtube.com/watch?v=V_xro1bcAuA",
            "channel": "freeCodeCamp.org",
            "duration": "25h 00m",
            "thumbnail": "https://img.youtube.com/vi/V_xro1bcAuA/hqdefault.jpg"
        }
    ],
    "docker": [
        {
            "title": "Docker Tutorial for Beginners",
            "url": "https://www.youtube.com/watch?v=pTFZFxd4hOI",
            "channel": "Programming with Mosh",
            "duration": "2h 10m",
            "thumbnail": "https://img.youtube.com/vi/pTFZFxd4hOI/hqdefault.jpg"
        },
        {
            "title": "Docker in 100 Seconds",
            "url": "https://www.youtube.com/watch?v=Gjnup-PuquQ",
            "channel": "Fireship",
            "duration": "2m 10m",
            "thumbnail": "https://img.youtube.com/vi/Gjnup-PuquQ/hqdefault.jpg"
        }
    ],
    "sql": [
        {
            "title": "SQL Tutorial - Full Database Course for Beginners",
            "url": "https://www.youtube.com/watch?v=HXV3zeQKqGY",
            "channel": "freeCodeCamp.org",
            "duration": "4h 20m",
            "thumbnail": "https://img.youtube.com/vi/HXV3zeQKqGY/hqdefault.jpg"
        }
    ],
    "aws": [
        {
            "title": "AWS Certified Cloud Practitioner Training Course",
            "url": "https://www.youtube.com/watch?v=SOTamWNgDKc",
            "channel": "freeCodeCamp.org",
            "duration": "13h 00m",
            "thumbnail": "https://img.youtube.com/vi/SOTamWNgDKc/hqdefault.jpg"
        }
    ],
    "linux": [
        {
            "title": "Linux Command Line for Beginners",
            "url": "https://www.youtube.com/watch?v=ZtqBQ68cfJc",
            "channel": "freeCodeCamp.org",
            "duration": "5h 00m",
            "thumbnail": "https://img.youtube.com/vi/ZtqBQ68cfJc/hqdefault.jpg"
        }
    ]
}

# Generic fallback videos by domain/topic title
DEFAULT_VIDEOS = [
    {
        "title": "Software Engineering & Developer Roadmap Crash Course",
        "url": "https://www.youtube.com/watch?v=zJgC5e_8VAc",
        "channel": "Traversy Media",
        "duration": "45m",
        "thumbnail": "https://img.youtube.com/vi/zJgC5e_8VAc/hqdefault.jpg"
    },
    {
        "title": "Computer Science & Technical Concepts Explained",
        "url": "https://www.youtube.com/watch?v=SzJ46YA_RaA",
        "channel": "Fireship",
        "duration": "12m",
        "thumbnail": "https://img.youtube.com/vi/SzJ46YA_RaA/hqdefault.jpg"
    }
]

# Comprehensive Questions Pool per Skill / Topic
MOCK_TEST_POOL = {
    "Python": [
        {
            "id": "py_1",
            "question": "Which of the following data structures in Python is immutable?",
            "options": ["List", "Dictionary", "Tuple", "Set"],
            "correct_index": 2,
            "explanation": "Tuples in Python are immutable, meaning their elements cannot be modified after creation."
        },
        {
            "id": "py_2",
            "question": "What is the primary function of Python's 'virtualenv' or 'venv' module?",
            "options": ["To compile Python bytecode into C", "To isolate project dependencies and package versions", "To execute multithreaded code faster", "To debug memory leaks"],
            "correct_index": 1,
            "explanation": "Virtual environments isolate package installations per project, preventing version conflicts."
        },
        {
            "id": "py_3",
            "question": "What does a generator function return when called?",
            "options": ["A list of all yields", "A generator iterator object", "The last yield value", "None"],
            "correct_index": 1,
            "explanation": "Calling a generator function returns a generator iterator object without executing the body immediately."
        },
        {
            "id": "py_4",
            "question": "Which keyword is used for exception handling cleanup that always runs?",
            "options": ["finally", "always", "catch", "defer"],
            "correct_index": 0,
            "explanation": "The 'finally' block always executes regardless of whether an exception occurred or was caught."
        }
    ],
    "FastAPI": [
        {
            "id": "fa_1",
            "question": "Which Python library does FastAPI use under the hood for data validation and serialization?",
            "options": ["Marshmallow", "Pydantic", "Cerberus", "WTForms"],
            "correct_index": 1,
            "explanation": "FastAPI uses Pydantic for type safety, validation, and JSON schema generation."
        },
        {
            "id": "fa_2",
            "question": "Which ASGI web server is standard for running FastAPI applications?",
            "options": ["Gunicorn", "Uvicorn", "WSGI", "Apache"],
            "correct_index": 1,
            "explanation": "Uvicorn is a lightning-fast ASGI server implementation for Python."
        },
        {
            "id": "fa_3",
            "question": "How do you inject shared logic like database sessions in FastAPI routes?",
            "options": ["Using Depends()", "Using Inject()", "Using @middleware", "Using global variables"],
            "correct_index": 0,
            "explanation": "FastAPI uses `Depends()` for dependency injection, managing request lifecycles cleanly."
        }
    ],
    "React": [
        {
            "id": "re_1",
            "question": "What is the primary purpose of the Virtual DOM in React?",
            "options": ["To replace HTML completely", "To minimize direct DOM manipulation and optimize rendering speed", "To store server database records", "To execute WebAssembly code"],
            "correct_index": 1,
            "explanation": "React compares the Virtual DOM with the real DOM (reconciliation) and updates only changed elements."
        },
        {
            "id": "re_2",
            "question": "Which React hook is used to handle side effects like data fetching or subscriptions?",
            "options": ["useState", "useEffect", "useMemo", "useContext"],
            "correct_index": 1,
            "explanation": "useEffect lets functional components perform side effects after rendering."
        },
        {
            "id": "re_3",
            "question": "Why should keys be provided when rendering a list of items in React?",
            "options": ["To style individual elements", "To help React identify which items have changed, added, or removed", "To prevent CSS collisions", "To enable server side rendering"],
            "correct_index": 1,
            "explanation": "Keys give elements a stable identity across renders so React can reorder or update them efficiently."
        }
    ],
    "Machine Learning": [
        {
            "id": "ml_1",
            "question": "What is the main goal of Supervised Learning?",
            "options": ["To group unlabeled data into clusters", "To learn a mapping from input features to known target labels", "To reward an agent for environment interactions", "To compress dimensionality"],
            "correct_index": 1,
            "explanation": "Supervised learning algorithms are trained on labeled data to predict outcomes for unseen input."
        },
        {
            "id": "ml_2",
            "question": "What happens when a Machine Learning model is 'overfitted'?",
            "options": ["It performs poorly on training data but well on test data", "It performs exceptionally well on training data but fails to generalize to test data", "It takes 0 seconds to train", "It has zero parameters"],
            "correct_index": 1,
            "explanation": "Overfitting occurs when a model learns noise and specific details of the training set rather than general patterns."
        },
        {
            "id": "ml_3",
            "question": "Which metric is best suited for evaluating an imbalanced binary classification dataset?",
            "options": ["Accuracy", "F1-Score / ROC-AUC", "Mean Squared Error", "R-squared"],
            "correct_index": 1,
            "explanation": "F1-Score and ROC-AUC measure precision and recall balance, which accuracy fails to represent on imbalanced data."
        }
    ],
    "Deep Learning": [
        {
            "id": "dl_1",
            "question": "Which activation function helps mitigate the vanishing gradient problem in deep neural networks?",
            "options": ["Sigmoid", "ReLU (Rectified Linear Unit)", "Tanh", "Linear"],
            "correct_index": 1,
            "explanation": "ReLU outputs max(0, x), providing a constant gradient of 1 for positive inputs to prevent vanishing gradients."
        },
        {
            "id": "dl_2",
            "question": "Which architecture is specifically designed for processing grid-structured data like images?",
            "options": ["Recurrent Neural Network (RNN)", "Convolutional Neural Network (CNN)", "Transformer", "Autoencoder"],
            "correct_index": 1,
            "explanation": "CNNs use spatial convolution filters to extract visual features from images."
        },
        {
            "id": "dl_3",
            "question": "What is the primary function of the backpropagation algorithm?",
            "options": ["To generate synthetic images", "To calculate loss gradients with respect to network weights using the chain rule", "To resize training images", "To initialize weights to zero"],
            "correct_index": 1,
            "explanation": "Backpropagation computes the gradient of the loss function for each weight by the chain rule."
        }
    ],
    "SQL": [
        {
            "id": "sql_1",
            "question": "Which SQL statement is used to combine rows from two or more tables based on a related column?",
            "options": ["GROUP BY", "JOIN", "UNION", "ORDER BY"],
            "correct_index": 1,
            "explanation": "JOIN clauses (INNER, LEFT, RIGHT, FULL) join columns from one or more tables using foreign key relationships."
        },
        {
            "id": "sql_2",
            "question": "What is the main benefit of creating a Database Index on a table column?",
            "options": ["It reduces disk storage size", "It speeds up data retrieval queries (SELECT)", "It automatically encrypts sensitive columns", "It prevents duplicate rows"],
            "correct_index": 1,
            "explanation": "Indexes use B-trees or hash maps to quickly locate rows without scanning the entire table."
        }
    ],
    "Docker": [
        {
            "id": "doc_1",
            "question": "What is the main difference between a Docker Container and a Virtual Machine?",
            "options": ["Containers require a hypervisor OS", "Containers share the host OS kernel, making them lightweight and fast", "VMs do not use disk space", "Docker containers cannot run Linux"],
            "correct_index": 1,
            "explanation": "Containers share the host kernel and isolate application processes, whereas VMs emulate full hardware."
        },
        {
            "id": "doc_2",
            "question": "Which Dockerfile instruction specifies the default command executed when a container starts?",
            "options": ["RUN", "FROM", "CMD", "COPY"],
            "correct_index": 2,
            "explanation": "CMD provides defaults for an executing container, whereas RUN executes build-time commands."
        }
    ],
    "AWS": [
        {
            "id": "aws_1",
            "question": "Which AWS service provides resizable virtual servers in the cloud?",
            "options": ["Amazon S3", "Amazon EC2", "Amazon DynamoDB", "AWS Lambda"],
            "correct_index": 1,
            "explanation": "Amazon EC2 (Elastic Compute Cloud) provides scalable virtual virtual machine instances."
        },
        {
            "id": "aws_2",
            "question": "What is Amazon S3 primarily used for?",
            "options": ["Relational database hosting", "Scalable object storage (files, images, backups)", "Running serverless Python code", "DNS routing"],
            "correct_index": 1,
            "explanation": "Amazon S3 (Simple Storage Service) is object storage for data, assets, and backups."
        }
    ]
}

def get_resources_for_topic(topic_name: str, skills: list) -> tuple:
    """
    Returns (youtube_videos_list, mock_test_dict) for a given topic and list of topic skills.
    """
    topic_lower = topic_name.lower()
    
    # 1. Match YouTube Videos
    videos = []
    for key, vlist in YOUTUBE_RESOURCES.items():
        if key in topic_lower or any(key in s.lower() for s in skills):
            videos.extend(vlist)
            
    if not videos:
        # Generate search query link video
        search_query = "+".join(topic_name.split())
        videos = [
            {
                "title": f"{topic_name} - Video Tutorial & Crash Course",
                "url": f"https://www.youtube.com/results?search_query={search_query}+tutorial",
                "channel": "YouTube Education",
                "duration": "Comprehensive",
                "thumbnail": "https://img.youtube.com/vi/rfscVS0vtbw/hqdefault.jpg"
            }
        ] + DEFAULT_VIDEOS
        
    # Deduplicate videos by URL
    seen_urls = set()
    unique_videos = []
    for v in videos:
        if v["url"] not in seen_urls:
            seen_urls.add(v["url"])
            unique_videos.append(v)
            
    # 2. Match Mock Test Questions
    questions = []
    for skill in skills:
        if skill in MOCK_TEST_POOL:
            questions.extend(MOCK_TEST_POOL[skill])
            
    # Fallback match by topic words
    if len(questions) < 3:
        for key, qlist in MOCK_TEST_POOL.items():
            if key.lower() in topic_lower:
                questions.extend(qlist)
                
    if len(questions) < 3:
        # Generic high-quality tech conceptual questions fallback
        questions = [
            {
                "id": f"q_gen_1_{hash(topic_name)%10000}",
                "question": f"In {topic_name}, what is considered a best practice for code modularity?",
                "options": [
                    "Writing all code in a single global file",
                    "Separating concerns into single-responsibility functions and modules",
                    "Avoiding unit tests completely",
                    "Hardcoding database password strings"
                ],
                "correct_index": 1,
                "explanation": "Separating concerns makes code maintainable, reusable, and easy to test."
            },
            {
                "id": f"q_gen_2_{hash(topic_name)%10000}",
                "question": f"When scaling systems for {topic_name}, what does horizontal scaling (scaling out) involve?",
                "options": [
                    "Upgrading CPU and RAM on a single server",
                    "Adding more server instances or nodes to share workload",
                    "Deleting old database records",
                    "Using only synchronous blocking calls"
                ],
                "correct_index": 1,
                "explanation": "Horizontal scaling adds more machine nodes to a cluster to handle increased demand."
            },
            {
                "id": f"q_gen_3_{hash(topic_name)%10000}",
                "question": "What is the primary benefit of Version Control Systems like Git?",
                "options": [
                    "To speed up internet connection",
                    "To track changes, enable team collaboration, and revert to past commits",
                    "To automatically fix syntax bugs",
                    "To replace databases"
                ],
                "correct_index": 1,
                "explanation": "Version control tracks code modifications over time and allows concurrent developer workflows."
            }
        ]
        
    # Deduplicate questions by ID
    seen_ids = set()
    unique_questions = []
    for q in questions:
        if q["id"] not in seen_ids:
            seen_ids.add(q["id"])
            unique_questions.append(q)
            
    mock_test = {
        "title": f"{topic_name} Knowledge Assessment",
        "passing_score": 70,
        "questions": unique_questions[:5] # Top 5 questions
    }
    
    return unique_videos[:4], mock_test
