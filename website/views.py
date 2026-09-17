from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


COMPANY_INFO = {
    "name": "Django Platforms Limited",
    "tagline": "Software development for a digitally transforming world.",
    "summary": (
        "Our proficient software development team creates robust, scalable, and user-friendly "
        "applications that streamline business processes, enhance customer experiences, and "
        "drive digital transformation."
    ),
    "short_intro": "We design and build digital systems that help organisations move faster, work smarter, and stay competitive.",
}


def home(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "website/index.html",
        {
            "company": COMPANY_INFO,
            "page_title": "Home",
            "featured_services": [
                "AI & automation",
                "Custom software engineering",
                "Cloud architecture",
                "Data & system integration",
            ],
            "clients": [
                {
                    "name": "Malinyi Ventures Co Ltd",
                    "logo": "/static/images/clients/malinyi-ventures.png",
                    "url": "",
                    "platform": "Website",
                },
                {
                    "name": "Royal",
                    "logo": "/static/images/clients/royal.png",
                    "url": "",
                    "platform": "Client partner",
                },
                {
                    "name": "Duka Ni Kwetu",
                    "logo": "/static/images/clients/duka-ni-kwetu.png",
                    "url": "",
                    "platform": "Client partner",
                },
                {
                    "name": "Ametrine",
                    "logo": "/static/images/clients/ametrine.jpeg",
                    "url": "",
                    "platform": "Client partner",
                },
                {
                    "name": "PayGuard",
                    "logo": "/static/images/clients/payguard.png",
                    "url": "",
                    "platform": "Client partner",
                },
                {
                    "name": "Premium Safety",
                    "logo": "/static/images/clients/premium-safety.png",
                    "url": "",
                    "platform": "Client partner",
                },
                {
                    "name": "Wooble",
                    "logo": "/static/images/clients/wooble.png",
                    "url": "",
                    "platform": "Client partner",
                },
            ],
            "remarks": [
                {
                    "quote": "Django Platforms helped us turn a complex operational challenge into a clear, dependable digital experience.",
                    "name": "Client testimonial",
                    "role": "Add client role or company",
                },
                {
                    "quote": "The team combined thoughtful product thinking with the engineering discipline we needed to move forward confidently.",
                    "name": "Client testimonial",
                    "role": "Add client role or company",
                },
                {
                    "quote": "A practical technology partner from the first conversation through delivery and beyond.",
                    "name": "Client testimonial",
                    "role": "Add client role or company",
                },
            ],
            "mission": "To design practical digital systems that solve real business problems, blend human insight with technology, and provide lasting operational value.",
            "principles": [
                "Human-centred product design",
                "Secure and scalable engineering",
                "Clear delivery and measurable impact",
            ],
            "services": [
                {
                    "title": "Software Development",
                    "description": "Robust, scalable, and user-friendly applications that streamline business processes and enhance customer experiences.",
                },
                {
                    "title": "AI & Automation",
                    "description": "Intelligent workflows and AI-driven experiences that reduce manual effort and increase business speed.",
                },
                {
                    "title": "Cloud & DevOps",
                    "description": "Reliable cloud architecture and deployment pipelines engineered for scale, resilience, and performance.",
                },
                {
                    "title": "Product Engineering",
                    "description": "From idea validation to delivery, we shape digital products that are useful, premium, and ready for growth.",
                },
                {
                    "title": "Data & Integration",
                    "description": "Connected systems that unify data sources and unlock meaningful insight across teams and platforms.",
                },
                {
                    "title": "Digital Transformation",
                    "description": "Practical technology strategy and execution that modernises operations and accelerates innovation.",
                },
                {
                    "title": "Cybersecurity",
                    "description": "Security-minded engineering and resilient foundations that protect your people, products, and data.",
                },
            ],
            "contact_info": {
                "emails": ["info@django.co.tz", "sales@django.co.tz"],
                "phones": ["+255 719 462 863", "+255 788 077 554"],
                "location": "KV House 2nd Floor, Tegeta - Dar es salaam.",
                "working_days": "Monday - Saturday",
                "working_hours": "08:00 am - 17:00 pm",
            },
        },
    )


def about(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "website/about.html",
        {
            "company": COMPANY_INFO,
            "page_title": "About",
            "mission": "To design practical digital systems that solve real business problems, blend human insight with technology, and provide lasting operational value.",
            "principles": [
                "Human-centred product design",
                "Secure and scalable engineering",
                "Clear delivery and measurable impact",
            ],
        },
    )


def services(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "website/services.html",
        {
            "company": COMPANY_INFO,
            "page_title": "Services",
            "services": [
                {
                    "title": "Software Development",
                    "description": "Our proficient software development team creates robust, scalable, and user-friendly applications that streamline business processes, enhance customer experiences, and drive digital transformation.",
                },
                {
                    "title": "AI & Automation",
                    "description": "Intelligent workflows, process automation, and AI-driven experiences that reduce manual effort and increase business speed.",
                },
                {
                    "title": "Cloud & DevOps",
                    "description": "Reliable deployment pipelines, modern cloud architecture, and systems engineered for scale, resilience, and performance.",
                },
                {
                    "title": "Product Engineering",
                    "description": "From idea validation to delivery, we help shape digital products that are useful, premium, and ready for growth.",
                },
                {
                    "title": "Data & Integration",
                    "description": "Connected systems that unify data sources and unlock meaningful business insight across teams and platforms.",
                },
                {
                    "title": "Digital Transformation",
                    "description": "Practical technology strategy and execution that modernises operations and accelerates long-term innovation.",
                },
            ],
        },
    )


def contact(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "website/contact.html",
        {
            "company": COMPANY_INFO,
            "page_title": "Contact",
            "contact_info": {
                "emails": ["info@django.co.tz", "sales@django.co.tz"],
                "phones": ["+255 719 462 863", "+255 788 077 554"],
                "location": "KV House 2nd Floor, Tegeta - Dar es salaam.",
                "working_days": "Monday - Saturday",
                "working_hours": "08:00 am - 17:00 pm",
            },
        },
    )


def projects(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "website/projects.html",
        {
            "company": COMPANY_INFO,
            "page_title": "Projects",
            "projects": [
                {
                    "title": "Project showcase coming soon",
                    "category": "Digital platform",
                    "description": "Add a completed project here with its story, technology, outcomes, and a link to the live product.",
                    "url": "",
                },
                {
                    "title": "Your next transformation story",
                    "category": "AI & automation",
                    "description": "Share the challenge, the solution Django Platforms delivered, and the measurable value created for the client.",
                    "url": "",
                },
                {
                    "title": "Your next product launch",
                    "category": "Software engineering",
                    "description": "Showcase the product experience, the technology behind it, and how it helps people work or live better.",
                    "url": "",
                },
            ],
        },
    )
