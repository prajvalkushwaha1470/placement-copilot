"""Structured lesson content for the HTML from Scratch course."""

HTML_FROM_SCRATCH_COURSE = {
    "slug": "html-from-scratch",
    "title": "HTML from Scratch",
    "description": (
        "Learn HTML from the ground up — document structure, tags, links, images, "
        "lists, tables, forms, and semantic HTML. Perfect for beginners with "
        "interactive examples and AI tutor support."
    ),
    "category": "Web Development",
    "level": "beginner",
    "estimated_hours": 6,
    "is_published": True,
}

HTML_LESSONS = [
    {
        "slug": "introduction-to-html",
        "title": "Introduction to HTML",
        "summary": "What HTML is, how browsers render pages, and your first tag.",
        "order_index": 1,
        "estimated_minutes": 20,
        "starter_code": "<h1>Hello, World!</h1>\n<p>My first HTML page.</p>",
        "content_json": {
            "intro": "HTML (HyperText Markup Language) is the standard language for creating web pages. It uses tags to structure content that browsers display.",
            "sections": [
                {
                    "type": "explanation",
                    "title": "What is HTML?",
                    "content": "HTML is not a programming language — it is a markup language. You wrap content in tags like <h1> and <p> to tell the browser what each piece of content is.",
                },
                {
                    "type": "syntax",
                    "title": "Basic tag syntax",
                    "code": "<tagname>Content goes here</tagname>",
                },
                {
                    "type": "example",
                    "title": "Your first heading",
                    "code": "<h1>Hello, World!</h1>",
                    "explanation": "The h1 tag creates the most important heading on the page.",
                },
                {
                    "type": "key_points",
                    "items": [
                        "HTML files usually end with .html",
                        "Tags come in pairs: opening <tag> and closing </tag>",
                        "Browsers ignore extra whitespace between tags",
                        "HTML describes structure; CSS handles styling",
                    ],
                },
                {
                    "type": "common_mistakes",
                    "items": [
                        "Forgetting the closing tag",
                        "Using wrong tag names (e.g. <header> vs <head>)",
                        "Expecting HTML to perform calculations like JavaScript",
                    ],
                },
                {
                    "type": "practice",
                    "prompt": "Try changing the heading text and adding a second paragraph below it.",
                },
            ],
        },
        "exercises": [
            {
                "exercise_type": "mcq",
                "prompt": "What does HTML stand for?",
                "choices_json": [
                    "HyperText Markup Language",
                    "High Tech Modern Language",
                    "Home Tool Markup Language",
                    "Hyper Transfer Mark Language",
                ],
                "answer_json": 0,
                "explanation": "HTML stands for HyperText Markup Language — the foundation of every web page.",
                "difficulty": "easy",
            },
            {
                "exercise_type": "mcq",
                "prompt": "Which tag creates the largest heading?",
                "choices_json": ["<h6>", "<h1>", "<head>", "<header>"],
                "answer_json": 1,
                "explanation": "h1 is the top-level heading; h6 is the smallest.",
                "difficulty": "easy",
            },
        ],
    },
    {
        "slug": "html-document-structure",
        "title": "HTML Document Structure",
        "summary": "The essential skeleton every HTML page needs: doctype, html, head, and body.",
        "order_index": 2,
        "estimated_minutes": 25,
        "starter_code": (
            "<!DOCTYPE html>\n<html>\n<head>\n  <title>My Page</title>\n</head>\n"
            "<body>\n  <h1>Welcome</h1>\n</body>\n</html>"
        ),
        "content_json": {
            "intro": "Every valid HTML document follows a standard structure. Browsers expect certain tags in a specific order.",
            "sections": [
                {
                    "type": "explanation",
                    "title": "The HTML skeleton",
                    "content": "A complete page has: DOCTYPE declaration, html root element, head (metadata), and body (visible content).",
                },
                {
                    "type": "syntax",
                    "title": "Minimal HTML5 document",
                    "code": (
                        "<!DOCTYPE html>\n<html>\n<head>\n  <title>Page Title</title>\n"
                        "</head>\n<body>\n  <!-- visible content -->\n</body>\n</html>"
                    ),
                },
                {
                    "type": "example",
                    "title": "Head vs Body",
                    "code": (
                        "<head>\n  <title>Learn HTML</title>\n  <meta charset=\"UTF-8\">\n"
                        "</head>\n<body>\n  <p>This text appears on the page.</p>\n</body>"
                    ),
                    "explanation": "The title appears in the browser tab. The body content appears in the page window.",
                },
                {
                    "type": "key_points",
                    "items": [
                        "<!DOCTYPE html> tells the browser to use HTML5",
                        "<head> contains metadata not shown on the page",
                        "<body> contains everything the user sees",
                        "<title> sets the browser tab label",
                    ],
                },
                {
                    "type": "common_mistakes",
                    "items": [
                        "Putting visible content inside <head>",
                        "Omitting <!DOCTYPE html> (causes quirks mode in older browsers)",
                        "Nesting body inside head or vice versa",
                    ],
                },
                {
                    "type": "practice",
                    "prompt": "Add a meta charset tag and change the page title to your name.",
                },
            ],
        },
        "exercises": [
            {
                "exercise_type": "mcq",
                "prompt": "Where does the visible page content go?",
                "choices_json": ["<head>", "<body>", "<title>", "<meta>"],
                "answer_json": 1,
                "explanation": "All visible content belongs inside the <body> element.",
                "difficulty": "easy",
            },
            {
                "exercise_type": "code",
                "prompt": "Which element sets the text shown in the browser tab?",
                "choices_json": None,
                "answer_json": "title",
                "explanation": "The <title> element inside <head> sets the browser tab title.",
                "difficulty": "easy",
            },
        ],
    },
    {
        "slug": "headings-and-paragraphs",
        "title": "Headings and Paragraphs",
        "summary": "Structure text with h1–h6 headings and paragraph tags.",
        "order_index": 3,
        "estimated_minutes": 20,
        "starter_code": (
            "<h1>Main Title</h1>\n<h2>Section</h2>\n<p>A paragraph of text.</p>\n"
            "<p>Another paragraph.</p>"
        ),
        "content_json": {
            "intro": "Headings create hierarchy; paragraphs group sentences into readable blocks.",
            "sections": [
                {
                    "type": "explanation",
                    "title": "Heading hierarchy",
                    "content": "Use h1 once per page for the main title. Use h2 for sections, h3 for subsections, down to h6. Don't skip levels for accessibility.",
                },
                {
                    "type": "syntax",
                    "title": "Headings and paragraphs",
                    "code": (
                        "<h1>Article Title</h1>\n<h2>Introduction</h2>\n"
                        "<p>First paragraph here.</p>\n<p>Second paragraph here.</p>"
                    ),
                },
                {
                    "type": "example",
                    "title": "Blog post structure",
                    "code": (
                        "<h1>My Trip to Goa</h1>\n<h2>Day 1</h2>\n"
                        "<p>We arrived at the beach...</p>\n<h2>Day 2</h2>\n"
                        "<p>We visited old forts...</p>"
                    ),
                    "explanation": "Headings help readers scan content; paragraphs keep text readable.",
                },
                {
                    "type": "key_points",
                    "items": [
                        "Only one h1 per page is recommended",
                        "p tags automatically add spacing between blocks",
                        "Headings improve SEO and screen reader navigation",
                        "Use headings for structure, not for font size (use CSS for styling)",
                    ],
                },
                {
                    "type": "common_mistakes",
                    "items": [
                        "Using h1 for every line of text",
                        "Skipping from h1 to h4 without h2/h3",
                        "Using <br> repeatedly instead of <p> tags",
                    ],
                },
                {
                    "type": "practice",
                    "prompt": "Create a short article with one h1, two h2 sections, and two paragraphs each.",
                },
            ],
        },
        "exercises": [
            {
                "exercise_type": "mcq",
                "prompt": "How many h1 tags should a page ideally have?",
                "choices_json": ["As many as needed", "One", "Exactly six", "None"],
                "answer_json": 1,
                "explanation": "One h1 per page clearly identifies the main topic for users and search engines.",
                "difficulty": "easy",
            },
        ],
    },
    {
        "slug": "links-and-images",
        "title": "Links and Images",
        "summary": "Connect pages with anchor tags and embed images.",
        "order_index": 4,
        "estimated_minutes": 25,
        "starter_code": (
            '<a href="https://example.com">Visit Example</a>\n'
            '<img src="https://via.placeholder.com/150" alt="Placeholder image">'
        ),
        "content_json": {
            "intro": "Links navigate between pages; images add visual content. Both are essential HTML elements.",
            "sections": [
                {
                    "type": "explanation",
                    "title": "Anchor tags",
                    "content": "The <a> tag creates hyperlinks. The href attribute specifies the destination URL.",
                },
                {
                    "type": "syntax",
                    "title": "Links and images",
                    "code": (
                        '<a href="https://google.com">Go to Google</a>\n'
                        '<img src="photo.jpg" alt="Description of photo">'
                    ),
                },
                {
                    "type": "example",
                    "title": "Link to another page",
                    "code": '<a href="about.html">About Us</a>',
                    "explanation": "Relative paths like about.html link to files in the same folder.",
                },
                {
                    "type": "key_points",
                    "items": [
                        "img is a self-closing tag (no closing tag needed in HTML5)",
                        "alt text on images is required for accessibility",
                        "Use target=\"_blank\" to open links in a new tab",
                        "Always use descriptive link text, not 'click here'",
                    ],
                },
                {
                    "type": "common_mistakes",
                    "items": [
                        "Missing alt attribute on images",
                        "Broken href URLs",
                        "Using images of text instead of actual text",
                    ],
                },
                {
                    "type": "practice",
                    "prompt": "Add a link to your favorite website and an image with proper alt text.",
                },
            ],
        },
        "exercises": [
            {
                "exercise_type": "mcq",
                "prompt": "Which attribute specifies the link destination?",
                "choices_json": ["src", "href", "alt", "link"],
                "answer_json": 1,
                "explanation": "The href attribute on <a> tags holds the URL.",
                "difficulty": "easy",
            },
            {
                "exercise_type": "mcq",
                "prompt": "Why is the alt attribute important on images?",
                "choices_json": [
                    "It makes images load faster",
                    "It provides text for accessibility and when images fail to load",
                    "It changes image size",
                    "It is optional and never needed",
                ],
                "answer_json": 1,
                "explanation": "alt text helps screen readers and displays when the image cannot load.",
                "difficulty": "easy",
            },
        ],
    },
    {
        "slug": "lists-and-tables",
        "title": "Lists and Tables",
        "summary": "Organize data with ordered, unordered lists and HTML tables.",
        "order_index": 5,
        "estimated_minutes": 30,
        "starter_code": (
            "<ul>\n  <li>HTML</li>\n  <li>CSS</li>\n</ul>\n"
            "<ol>\n  <li>Step one</li>\n  <li>Step two</li>\n</ol>"
        ),
        "content_json": {
            "intro": "Lists group related items; tables display tabular data in rows and columns.",
            "sections": [
                {
                    "type": "explanation",
                    "title": "List types",
                    "content": "ul (unordered) shows bullet points. ol (ordered) shows numbered items. Each item is an li element.",
                },
                {
                    "type": "syntax",
                    "title": "Unordered list",
                    "code": "<ul>\n  <li>Item one</li>\n  <li>Item two</li>\n</ul>",
                },
                {
                    "type": "example",
                    "title": "Simple table",
                    "code": (
                        "<table>\n  <tr>\n    <th>Name</th>\n    <th>Score</th>\n  </tr>\n"
                        "  <tr>\n    <td>Alice</td>\n    <td>95</td>\n  </tr>\n</table>"
                    ),
                    "explanation": "tr = row, th = header cell, td = data cell.",
                },
                {
                    "type": "key_points",
                    "items": [
                        "Use ul for menus and feature lists",
                        "Use ol for step-by-step instructions",
                        "Tables should be used for data, not page layout",
                        "th cells are bold by default and indicate column headers",
                    ],
                },
                {
                    "type": "common_mistakes",
                    "items": [
                        "Using tables for entire page layouts (use CSS Grid/Flexbox instead)",
                        "Forgetting li inside ul/ol",
                        "Missing th for table headers",
                    ],
                },
                {
                    "type": "practice",
                    "prompt": "Create a shopping list (ul) and a table with 2 columns and 3 rows of data.",
                },
            ],
        },
        "exercises": [
            {
                "exercise_type": "mcq",
                "prompt": "Which tag creates a numbered list?",
                "choices_json": ["<ul>", "<ol>", "<li>", "<list>"],
                "answer_json": 1,
                "explanation": "ol stands for ordered list — items are numbered automatically.",
                "difficulty": "easy",
            },
        ],
    },
    {
        "slug": "forms-basics",
        "title": "Forms Basics",
        "summary": "Collect user input with forms, inputs, labels, and buttons.",
        "order_index": 6,
        "estimated_minutes": 30,
        "starter_code": (
            '<form>\n  <label for="name">Name:</label>\n'
            '  <input type="text" id="name" name="name">\n'
            '  <button type="submit">Submit</button>\n</form>'
        ),
        "content_json": {
            "intro": "Forms let users submit data — logins, searches, registrations. Every placement interview may ask about form handling.",
            "sections": [
                {
                    "type": "explanation",
                    "title": "Form elements",
                    "content": "A form wraps input fields. Common inputs: text, email, password, checkbox, radio, submit button.",
                },
                {
                    "type": "syntax",
                    "title": "Basic form",
                    "code": (
                        '<form action="/submit" method="post">\n'
                        '  <label for="email">Email:</label>\n'
                        '  <input type="email" id="email" name="email">\n'
                        '  <button type="submit">Send</button>\n</form>'
                    ),
                },
                {
                    "type": "example",
                    "title": "Label + input pairing",
                    "code": (
                        '<label for="username">Username</label>\n'
                        '<input type="text" id="username" name="username">'
                    ),
                    "explanation": "The for attribute on label must match the input id — clicking the label focuses the input.",
                },
                {
                    "type": "key_points",
                    "items": [
                        "name attribute is sent to the server on submit",
                        "type=\"email\" adds basic validation in modern browsers",
                        "Always pair labels with inputs for accessibility",
                        "method=\"post\" sends data in the request body (safer for passwords)",
                    ],
                },
                {
                    "type": "common_mistakes",
                    "items": [
                        "Missing name attribute (data won't be submitted)",
                        "Unlabeled inputs hurt accessibility",
                        "Using GET for sensitive data like passwords",
                    ],
                },
                {
                    "type": "practice",
                    "prompt": "Build a login form with email, password fields, and a submit button.",
                },
            ],
        },
        "exercises": [
            {
                "exercise_type": "mcq",
                "prompt": "Which attribute connects a label to an input?",
                "choices_json": ["name", "for", "href", "action"],
                "answer_json": 1,
                "explanation": "The label's for attribute must match the input's id.",
                "difficulty": "easy",
            },
            {
                "exercise_type": "mcq",
                "prompt": "Which input type hides characters as the user types?",
                "choices_json": ["text", "hidden", "password", "email"],
                "answer_json": 2,
                "explanation": "type=\"password\" masks input for security.",
                "difficulty": "easy",
            },
        ],
    },
    {
        "slug": "semantic-html",
        "title": "Semantic HTML",
        "summary": "Use meaningful tags like header, nav, main, article, and footer.",
        "order_index": 7,
        "estimated_minutes": 25,
        "starter_code": (
            "<header>\n  <nav>\n    <a href=\"#\">Home</a>\n  </nav>\n</header>\n"
            "<main>\n  <article>\n    <h1>Article</h1>\n    <p>Content...</p>\n  </article>\n"
            "</main>\n<footer>\n  <p>&copy; 2025</p>\n</footer>"
        ),
        "content_json": {
            "intro": "Semantic HTML uses tags that describe meaning, not just appearance. It improves SEO, accessibility, and code clarity.",
            "sections": [
                {
                    "type": "explanation",
                    "title": "Why semantics matter",
                    "content": "Instead of div for everything, use header, nav, main, section, article, aside, footer. Screen readers and search engines understand your page better.",
                },
                {
                    "type": "syntax",
                    "title": "Page layout with semantic tags",
                    "code": (
                        "<header>Site header</header>\n<nav>Navigation links</nav>\n"
                        "<main>\n  <article>Main content</article>\n</main>\n"
                        "<footer>Footer info</footer>"
                    ),
                },
                {
                    "type": "example",
                    "title": "Blog article",
                    "code": (
                        "<article>\n  <header>\n    <h1>Post Title</h1>\n"
                        "    <time datetime=\"2025-01-15\">Jan 15, 2025</time>\n  </header>\n"
                        "  <p>Article body...</p>\n</article>"
                    ),
                    "explanation": "article wraps self-contained content; header inside article is the article's header, not the page header.",
                },
                {
                    "type": "key_points",
                    "items": [
                        "main should appear once per page",
                        "nav is for major navigation blocks",
                        "article is for independent content (blog posts, news items)",
                        "Semantic HTML is frequently asked in frontend interviews",
                    ],
                },
                {
                    "type": "common_mistakes",
                    "items": [
                        "Using div for everything when semantic tags fit",
                        "Multiple main elements on one page",
                        "Confusing header (element) with h1 (heading tag)",
                    ],
                },
                {
                    "type": "practice",
                    "prompt": "Restructure a page using header, nav, main, article, and footer.",
                },
            ],
        },
        "exercises": [
            {
                "exercise_type": "mcq",
                "prompt": "Which element wraps the primary content of a page?",
                "choices_json": ["<div>", "<main>", "<section>", "<body>"],
                "answer_json": 1,
                "explanation": "<main> identifies the dominant content of the document.",
                "difficulty": "easy",
            },
            {
                "exercise_type": "mcq",
                "prompt": "Why do companies care about semantic HTML in interviews?",
                "choices_json": [
                    "It makes pages load slower",
                    "It improves accessibility, SEO, and maintainability",
                    "It replaces CSS entirely",
                    "It is only for old browsers",
                ],
                "answer_json": 1,
                "explanation": "Semantic HTML shows you understand web standards and professional front-end practices.",
                "difficulty": "medium",
            },
        ],
    },
]
